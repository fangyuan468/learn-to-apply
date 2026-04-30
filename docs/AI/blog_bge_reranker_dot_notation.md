# 微调 BGE Reranker:让模型读懂 dot-notation 结构化文档

> 一次针对 `bge-reranker-v2-m3` 的小规模领域微调实践笔记。重点不在"跑通训练",而在搞清楚:为什么通用 reranker 在结构化数据上掉分、怎么用最小代价把它救回来、怎么验证它真的变好了。

---

## 1. 背景:RAG 里 reranker 的位置,和它会在哪类数据上失手

典型 RAG 检索链路通常是两段:

```
用户 query
   │
   ▼
[召回阶段] BM25 / 向量检索 → Top-N 候选 (N 可能上百)
   │
   ▼
[精排阶段] Cross-Encoder Reranker → 取 Top-K (K 通常 5~20)
   │
   ▼
[生成阶段] LLM 基于 Top-K 文档作答
```

精排阶段常用的就是 cross-encoder 类的 reranker(`bge-reranker-v2-m3`、`mxbai-rerank-large` 等)。它的作用是把召回阶段宽召回来的文档,按 query 真实相关性重排,然后把低分文档丢掉,只把高分文档喂给 LLM。

**问题来了:这一步如果给真正相关的文档打了低分,后面 LLM 就根本看不到正确证据,自然答不对。**

我遇到的具体场景是:用户上传 Excel/JSON/CSV 这类结构化数据,系统把它转换成"扁平化"的 **dot-notation** 形式后再做检索。结构大致长这样:

```text
xlsx.0.Name=Test1
xlsx.0.Power=20
xlsx.0.Location=India
xlsx.0.Amount=100
xlsx.0.Service Type=Internet
xlsx.0.Department=1234

xlsx.1.Name=Test2
xlsx.1.Power=30
xlsx.1.Location=Australia
xlsx.1.Amount=200
xlsx.1.Service Type=Colocation
xlsx.1.Department=5678
```

用户问 *"I need a dataset named 'test1' for testing. Could you help me get it?"*,正确答案显然是包含 `Name=Test1` 的那一段。但实测 `bge-reranker-v2-m3` 给到的分数只有 **0.45 ~ 0.70** 区间,排序也不稳定 —— 已经处于会被阈值过滤掉的危险区。

**为什么 reranker 会在 dot-notation 上掉分?** 核心原因是预训练语料里这种"路径式键值对"几乎不存在,模型见过的"自然语言 ↔ 自然语言"对齐知识没法直接迁移到"自然语言 ↔ 结构化路径"上 —— 它分不清 `xlsx.0.Name=Test1` 是不是真的"包含名为 test1 的数据集"。

---

## 2. 方案权衡:换模型 / 改 prompt / 改数据 / 微调?

挨个掂量:

| 思路 | 代价 | 结论 |
|---|---|---|
| 换更大的 reranker | 推理成本上升,且未必针对结构化数据训练过 | 没把握 |
| 在召回前把 dot-notation 还原成自然语言句子 | 改动检索链路、重建索引 | 工作量大、回退困难 |
| 给 LLM 加 prompt 让它"宽容"低分文档 | 噪声会被一起带进上下文,影响生成质量 | 治标不治本 |
| **微调 reranker,让它学会读 dot-notation** | 数据需要造,训练需要 GPU,但只动一个组件 | **最小侵入,选这个** |

只动一个 cross-encoder 模型,上下游不变,坏了能立刻回滚到原模型 —— 这个属性在生产环境里非常重要。

---

## 3. 训练数据:格式、来源、负样本策略

### 3.1 BGE Reranker 训练数据格式

参考[官方文档](https://github.com/FlagOpen/FlagEmbedding/blob/master/examples/finetune/reranker/README.md):

```json
{
  "query": "string",
  "pos":   ["string", ...],
  "neg":   ["string", ...],
  "pos_scores": [float, ...],
  "neg_scores": [float, ...],
  "prompt": "string"
}
```

字段含义:

- `query`:用户查询。
- `pos`:与 query 真正相关的文档(正样本)。
- `neg`:与 query 无关或弱相关的文档(负样本)。一般每条 query 配 7 条负样本(配合 `--train_group_size 8`,即 1 正 7 负)。
- `pos_scores` / `neg_scores`:可选,**软标签**,用于知识蒸馏。不传时框架会回退到默认行为(类似 BM25 那一类启发式打分)。
- `prompt`:可选,覆盖默认提示词。框架默认是:

> *Given a query A and a passage B, determine whether the passage contains an answer to the query by providing a prediction of either 'Yes' or 'No'.*

实际训练样本(单行 JSONL):

```json
{"query":"How to get the email field from a nested JSON object?","pos":["user.contacts.0.email"],"neg":["Use obj.get('email') after parsing","Call parse_json() to extract email","Email is in the header of the JSON file","Read the raw JSON stream for email","Check the 'contact_info' key for address","Use regex to pull out email addresses","Use jsonpath '$..email' to extract emails"]}
```

注意这条样本的设计意图:**正样本是 dot-notation 路径,负样本是"听起来很像、但不是 dot-notation"的自然语言描述。** 这正是要让模型学的判别边界。

### 3.2 数据怎么来

两条路并行:

**(a) LLM 合成。** 给一个能力较强的 LLM(Llama 3.1 / Llama 4 / GPT 系列均可)一个固定模板,让它一次产 N 条 `query/pos/neg` JSONL。模板里要明确:

- 输出必须是合法 JSONL,每行 `query`、`pos`、`neg` 三个键。
- `pos` 长度恰好为 1,值必须是合法的 dot-notation。
- `neg` 长度恰好为 7,**主题相关但不是 dot-notation 形式**。
- 多样性要求:覆盖编程、配置、数据提取等不同领域。

LLM 返回后用正则 `re.findall(r'({.*?})', resp, re.DOTALL)` 抽 JSON 行,再 `json.loads` + 字段校验,扔掉不合规的。这一步必须有,因为 LLM 会偶尔吐脏数据。

**(b) 真实数据反推。** 把业务里实际会出现的 JSON / CSV 样本,先 dot-flatten 一遍生成"候选答案",再让 LLM 围绕这些字段值生成自然语言提问。负样本采用**跨 query 互采样**:从其他 query 的正样本/候选里随机挑 7 条,保证它们和当前 query 主题不同但形式相近。

我这次的训练集大约 14k 条,基本是 (a) 合成路线撑起来的。

### 3.3 负样本质量决定上限

cross-encoder 的微调对负样本极敏感。两种常见错误:

1. **负样本太简单**(比如随机抽完全无关领域的句子)→ 模型学到的是"分主题",不是"分相关性"。
2. **负样本是假阴性**(实际上能回答 query,只是没被标注为正)→ 训练信号自相矛盾,loss 下不去。

我的策略是 LLM 在生成时就要求"on the same topic but not in dot-notation form",逼出**hard negatives**。这一点比堆数据量重要得多。

---

## 4. 训练:环境、参数、为什么这么配

### 4.1 环境

基础镜像 `pytorch:2.5.1-cuda12.4-cudnn9-devel`,关键依赖:

```bash
pip install -U "FlagEmbedding[finetune]" huggingface_hub
pip install flash-attn==2.7.3
```

显存方面:`bge-reranker-v2-m3` 是 568M 参数的 XLM-Roberta-large,微调时按下面的参数,**实测 10GB 显存不够**(梯度检查点 + fp16 + batch=2 也不够),稳妥起见用 24GB 以上的卡(我用的 H100 40GB)。

### 4.2 训练命令

```bash
torchrun --nproc_per_node=1 -m FlagEmbedding.finetune.reranker.encoder_only.base \
    --model_name_or_path BAAI/bge-reranker-v2-m3 \
    --train_data ./dataset/bge_pre_format.jsonl \
    --output_dir ./output/bge-reranker-finetune \
    --deepspeed ./ds_stage0.json \
    --train_group_size 8 \
    --query_max_len 512 \
    --passage_max_len 1024 \
    --pad_to_multiple_of 8 \
    --knowledge_distillation False \
    --overwrite_output_dir \
    --learning_rate 6e-7 \
    --fp16 \
    --num_train_epochs 2 \
    --per_device_train_batch_size 2 \
    --gradient_accumulation_steps 1 \
    --dataloader_drop_last True \
    --warmup_ratio 0.1 \
    --gradient_checkpointing \
    --weight_decay 0.01 \
    --logging_steps 1 \
    --save_steps 3000
```

### 4.3 关键参数解读(只挑容易踩坑的讲)

- `--learning_rate 6e-7`:**比常见的 1e-5 / 6e-5 小 1~2 个数量级**。原因:`bge-reranker-v2-m3` 已经是高质量预训练模型,我们只是教它一个新的"判别模式",学习率太大会把它已经学会的通用语义破坏掉(典型表现是 loss 一开始往下走,中段开始震荡上升)。
- `--train_group_size 8`:1 正 7 负,这个数对应数据里 `neg` 的长度,改 group_size 不改数据会报错。
- `--query_max_len 512` / `--passage_max_len 1024`:dot-notation 文档容易很长(一行一个键值对),给 passage 留 1024 token 比较合适。
- `--knowledge_distillation False`:因为没传 `pos_scores` / `neg_scores`,关掉蒸馏走标准对比损失。
- `--gradient_checkpointing` + `--fp16`:省显存的标配,代价是训练时间略增。
- `--warmup_ratio 0.1`:学习率小的时候,warmup 比例可以适当加大,让 optimizer 状态稳定。
- `--num_train_epochs 2`:微调 reranker 一般不需要太多 epoch,2~3 个差不多就到了,继续训会过拟合。

### 4.4 用 loss 曲线判断训练状态

把 `logging_steps=1` 拿到的 loss 画成折线,大致按下面三种形态判断:

- **健康**:平稳下降后小幅震荡收敛在低位 → 可以发布。
- **欠拟合**:loss 还在持续下降就停了 → 加 epoch 或加数据。
- **学习率过大**:loss 先降后升、或剧烈震荡 → **降学习率**(我这里就是从 1e-7 调到 6e-7 之间反复试,走了一段弯路)。

参考:[Exploring the Intricacies of Fine-tuning through Loss Metrics](https://community.openai.com/t/exploring-the-intricacies-of-fine-tuning-through-loss-metrics/820403)。

> 经验:模型本身已经收敛过,微调的目标是"在原能力上加一个判别头",而不是"重新学",所以**学习率宁可小,不要大**。loss 不漂亮的时候,第一反应应该是降 lr,而不是改架构。

---

## 5. 评估:不要只看一两个 case

### 5.1 同 query 多模型对比

最直观的检验:同一份 query + documents,跑基线模型 vs 微调模型,看分数和排序变化。

```text
query: I need a dataset named 'test1' for testing. Could you help me get it?

doc[14]  demo_Sheet1.0.Name=Test1\nPower=20\n...
   base_model_score:      0.6959
   finetuned_model_score: 0.9850     ← 大幅提升

doc[15]  demo.0.Name=Test1\nPower=20\n...
   base_model_score:      0.6034
   finetuned_model_score: 0.9882

doc[13]  xlsx.Name=Test1\nPower=20\n...
   base_model_score:      0.4485
   finetuned_model_score: 0.9897     ← 之前会被过滤掉,现在排第一档

doc[12]  Name:Test1, Power:20, Location:India, ...
   base_model_score:      0.2595
   finetuned_model_score: 0.8668
```

可以看到三件事:

1. 微调模型对 dot-notation 类正样本统一拉到了 0.85+。
2. 排序更稳定,几个变体格式(`xlsx.Name=` / `demo.0.Name=` / `Name:Test1, ...`)拿到的分数都在同一档。
3. 副作用:对最后那个**非 dot-notation 但语义匹配**的文档(`Name:Test1, Power:20, ...`)也被拉高了 → 模型学到的不是"看到点号就给高分",而是"识别出这是结构化字段表达"。这是好事。

### 5.2 用 BEIR 跑通用能力回归

只看自家 case 容易"过拟合到自己的样本"。建议同时在 [BEIR](https://github.com/beir-cellar/beir) 的公开数据集(`nfcorpus`、`scifact`、`fiqa` 等)上跑一遍,关注:

- `NDCG@10`、`MRR`、`Recall@10` 等指标相比基线**没有明显下降**。
- 如果某个领域指标显著掉了,说明微调让模型在通用场景上"遗忘"了一部分能力,需要回去调小学习率或在训练集里掺一些通用样本。

我的实测结论:用 6e-7 + 2 epoch 这套,通用 BEIR 指标基本持平,dot-notation 场景大幅提升 —— 这个 trade-off 是可以接受的。

### 5.3 灰度上线

不要一刀切替换。常规做法:

1. 在影子模式跑新模型,只记录分数不影响线上结果。
2. 小比例流量切到新模型,对比两组的端到端指标(用户点击 / 答案正确率 / 反馈)。
3. 全量。

---

## 6. 踩过的坑

1. **学习率拍脑袋**。一开始用了 `1e-5`,loss 直接震荡发散。降到 `1e-7` 又太保守,loss 几乎不动。最后落在 `6e-7`。微调高质量预训练模型,**lr 起点应该在 `1e-7 ~ 1e-6` 量级**,不要套通用经验里的 `1e-5`。
2. **显存不够静默崩溃**。10GB 卡跑 batch=2 + fp16 + gradient_checkpointing 仍然 OOM,而 OOM 信息可能被 deepspeed 包了一层不那么显眼,白白浪费时间。**先用一张大显存卡跑通,再考虑能不能瘦下来**。
3. **负样本来源太单一**。最早的负样本全是从同一类模板生成的,模型很快学到了模板特征而不是语义,offline 指标好看但线上无效。把负样本改成跨 query 采样后才正常。
4. **数据格式校验不严格**。LLM 合成的 JSONL 里偶尔会混进 markdown 代码块标记、双引号里嵌双引号、`pos` 长度不为 1 等问题,训练时会被框架默默过滤,看上去训练数据 14k 条,实际进 dataloader 只有 9k 条。**生成完一定要 strict 校验、统计有效条数**。
5. **没传 `pos_scores`/`neg_scores`** 也能训,但如果以后想做知识蒸馏(用一个更大模型给样本打软标签),需要把这两个字段补上,并把 `--knowledge_distillation` 打开。

---

## 7. 总结

- 通用 reranker 在 dot-notation 这种结构化文档上会系统性掉分,核心原因是预训练分布里没见过这种形式。
- 用 1~2 万条精心构造的样本(尤其是 hard negatives)做一次微调,就能把这一类 query 的分数从 0.4~0.7 拉到 0.85+,同时不显著影响通用能力。
- 关键不是"用多少数据",而是 **学习率小、负样本难、有 loss 曲线和 BEIR 双重验证**。
- 整个动作只替换 RAG 链路里的一个组件,可灰度、可回滚 —— 这是它在生产环境值得做的根本理由。

---

## 参考

- FlagEmbedding 官方微调文档:<https://github.com/FlagOpen/FlagEmbedding/blob/master/examples/finetune/reranker/README.md>
- 训练数据格式与 `pos_scores` / `neg_scores` 用途:<https://github.com/FlagOpen/FlagEmbedding/blob/master/examples/finetune/reranker/README.md#2-data-format>
- BEIR 评估基准:<https://github.com/beir-cellar/beir>
- Loss 曲线解读参考:<https://community.openai.com/t/exploring-the-intricacies-of-fine-tuning-through-loss-metrics/820403>
