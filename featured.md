# 精选文章

有些文章隔几年我还会翻出来看。这里按问题把它们串在一起，旧实验里的命令和版本以当时的环境为准。

## 把 Agent 放进开发流程

- [用 Codex 交付一个真实需求](docs/AI/codex-real-delivery.md) · 一次分段计数的改动，怎么从用户操作验到结果。
- [多 Agent 协作的坑](docs/AI/multi-agent-lessons.md) · 从重复排队的记录反推流程哪里出了问题。
- [沙盒的三种做法](docs/AI/agent-sandbox-thinking.md)和[日常权限怎么管](docs/AI/agent-permissions-credentials.md) · 隔离执行环境以后，还有哪些动作需要单独授权。

## 检索和识别

- [微调 BGE Reranker](docs/AI/blog_bge_reranker_dot_notation.md) · 结构化字段换个写法，排序分数为什么差这么多。
- [在真实业务里评估 RAG](docs/AI/rag-business-evaluation.md) · 重排进步了，用户为什么还没拿到正确答案。
- [OpenCV 和 Agent 一起切工程图](docs/AI/opencv-drawing-agent.md) · 跟着一条引线，检查尺寸究竟属于哪个视图。

## 从一块网卡走到 Kubernetes

1. [单机网桥](docs/Docker/docker-network-bridge.md) → [跨主机 Overlay](docs/Docker/docker-overlay-networks.md) → [路由模式](docs/Docker/docker-route-networks.md)。动手搭三遍，比较数据包走的路径。
2. [Kubernetes 上的 gRPC 负载均衡](docs/Kubernetes/problems/k8s-grpc-load-balance.md)和 [Ingress 方案](docs/Kubernetes/problems/k8s-ingress-grpc-load-balance.md)。对照看服务内部调用和外部入口。
3. [二次开发](docs/Kubernetes/developers/kubernetes-secondary-development.md) → [自定义控制器](docs/Kubernetes/developers/controller-crd.md)。从客户端操作资源走到控制器协调状态。

## 从现象追到实现

- **Linux** · [资源压力](docs/Linux/psi.md) → [Ftrace](docs/Linux/ftrace.md) → [内核调试](docs/Linux/gdb-kernel-debugging.md)
- **Go** · [Mutex 基础](docs/Golang/mutex-base.md) → [扩展操作](docs/Golang/mutex.md) → [Cond 和 Once](docs/Golang/cond-once.md)
- **数据库** · [MySQL 工作流](docs/Databases/MySQL/mysql-workflow.md) → [索引](docs/Databases/MySQL/mysql-index.md) → [事务](docs/Databases/MySQL/mysql-transaction.md) → [锁](docs/Databases/MySQL/mysql-lock.md)
- **查询引擎** · [关系数据库查询处理](docs/Databases/rdbms-fundamental.md) → [matrixone-rs 的分组绑定与常量折叠](docs/Databases/group-by-constant-folding.md)
- **向量检索** · [matrixone-rs 的 IVFFlat 排序修复](docs/Databases/ivfflat-round-null.md) · 用三行数据区分漏掉候选和排错顺序。

[全部文章，按首次入库年份排列](archive.md)
