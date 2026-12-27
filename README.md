# 学以致用

我做后端开发，以前爱拆开一个容器网络，看看包是怎么走的。最近我在琢磨，怎么把一件工程任务交给 Agent，再把结果一项项验回来。

[精选文章](featured.md) · [按年份归档](archive.md) · [GitHub](https://github.com/767829413/learn-to-apply)

## 最近在写

**最近在做 [matrixone-rs](https://github.com/fangyuan468/matrixone-rs)**

[matrixone-rs 开发笔记：向量索引查遍了所有簇，怎么还少一行？](docs/Databases/ivfflat-round-null.md) 三行数据，两个分簇，一条没有向量的记录。看看为什么扩大探测范围找不回它，查快照时它却出现在最后。

[matrixone-rs 开发笔记：GROUP BY 怎么认出 ABS(1) 和 1？](docs/Databases/group-by-constant-folding.md) 从一个分组报错追到 Rust 内核，再用同一组数据对照直查和两种预处理。

**把一件开发任务交给 Codex**

从知识库的一次计数改动开始，看看为什么三个返回结果需要四行验收数据，几个人协作又是怎么多排了一次队。

1. [我是如何使用 Codex 完成真实软件工程交付的](docs/AI/codex-real-delivery.md)
2. [从单 Agent 到多 Agent 协作，我踩过哪些坑](docs/AI/multi-agent-lessons.md)
3. [如何设计一个可控、可验证的 AI 编程工作流](docs/AI/verifiable-ai-workflow.md)
4. [Agent 的权限、沙盒与凭据管理](docs/AI/agent-permissions-credentials.md)
5. [从传统后端开发到 AI Native 开发，我的工作方式发生了什么变化](docs/AI/backend-to-ai-native.md)

**当模型读对了数字，却认错了零件**

6. [如何评估 RAG 系统在真实业务中的效果](docs/AI/rag-business-evaluation.md)
7. [用 OpenCV 切工程图，再让 Agent 看着裁图修正自己](docs/AI/opencv-drawing-agent.md)

## 从一个问题开始

- **服务扩容了，流量怎么还在原来的 Pod 上？** 从 [HTTP/2](docs/A-bit-of-everything/http2.md) 看到 [gRPC 负载均衡](docs/Kubernetes/problems/k8s-grpc-load-balance.md)。
- **机器很忙，到底卡在哪？** 从 [USE 方法](docs/Linux/use-method.md) 看到 [PSI](docs/Linux/psi.md)，再用 [Ftrace](docs/Linux/ftrace.md) 看内核里发生了什么。
- **一条 SQL 是怎么执行的？** 从[关系数据库查询处理](docs/Databases/rdbms-fundamental.md)读到 [TiDB SQL Parser](docs/Databases/TiDB/tidb-sql-parser.md)。

---

贵在坚持 · [MIT License](https://github.com/767829413/learn-to-apply/blob/main/LICENSE)
