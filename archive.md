# 按年份归档

按 Git 可追溯的首次入库年份整理，含早期迁入的文章和题解。新稿暂按整理年份归档。同年按主题排列，可用浏览器的页内查找定位标题。

## 2026 年 · 11 篇

### AI 工程 · 我的实践

- [Agent 的权限、沙盒与凭据管理](docs/AI/agent-permissions-credentials.md)
- [从传统后端开发到 AI Native 开发，我的工作方式发生了什么变化](docs/AI/backend-to-ai-native.md)
- [我是如何使用 Codex 完成真实软件工程交付的](docs/AI/codex-real-delivery.md)
- [从单 Agent 到多 Agent 协作，我踩过哪些坑](docs/AI/multi-agent-lessons.md)
- [用 OpenCV 切工程图，再让 Agent 看着裁图修正自己](docs/AI/opencv-drawing-agent.md)
- [如何评估 RAG 系统在真实业务中的效果](docs/AI/rag-business-evaluation.md)
- [如何设计一个可控、可验证的 AI 编程工作流](docs/AI/verifiable-ai-workflow.md)

### 数据库与存储

- [matrixone-rs · GROUP BY 与常量折叠](docs/Databases/group-by-constant-folding.md)
- [matrixone-rs · 向量索引查遍所有簇，怎么还少一行？](docs/Databases/ivfflat-round-null.md)

### 智能体与模型

- [聊聊 Agent 的沙盒](docs/AI/agent-sandbox-thinking.md)
- [微调 BGE Reranker:让模型读懂 dot-notation 结构化文档](docs/AI/blog_bge_reranker_dot_notation.md)

## 2025 年 · 11 篇

### AI 工程 · 译文与资料

- [构建高效 Agent](docs/AI/building-effective-agents.md)
- [AI代理的上下文工程：构建Manus的经验教训](docs/AI/context-engineering-building-manus-lessons.md)
- [构建可用于生产的智能体系统：Shopify Sidekick 的经验教训](docs/AI/production-ready-agentic-systems.md)

### 实验与随笔

- [Ubuntu 22.04 窗口透明化](docs/Play/ubuntu_window_transparency.md)

### 工程工具与环境

- [配置 pip install 国内镜像源加速](docs/Productivity/pip_config.md)

### 数据库与存储

- [MinIO 调研](docs/A-bit-of-everything/minio_first_experience.md)

### 智能体与模型

- [AI 编程时代：开发者与 AI 的最佳分工（思考文档）](docs/AI/ai_engineering_thinking.md)
- [用 Coding Agent 做深度研究](docs/AI/coding-agent-deepresearch.md)
- [硬件与推理引擎的精度差异](docs/AI/different-hardware-inference-engine-precision-diff.md)
- [LLM 推理优化与框架评测](docs/AI/llm-inference-optimization-and-framework-benchmark.md)
- [MCP 到底是个啥？](docs/AI/mcp-what.md)

## 2024 年 · 20 篇

### Kubernetes 问题排查

- [在 Kubernetes 上对 gRPC 进行负载均衡](docs/Kubernetes/problems/k8s-grpc-load-balance.md)
- [使用 Ingress 解决 gRPC 长连接负载不均衡的问题](docs/Kubernetes/problems/k8s-ingress-grpc-load-balance.md)

### MySQL 系列

- [MySQL配置](docs/Databases/MySQL/mysql-config.md)
- [MySQL使用指南](docs/Databases/MySQL/mysql-gui.md)
- [MySQL性能优化](docs/Databases/MySQL/mysql-improvement.md)
- [MySQL索引](docs/Databases/MySQL/mysql-index.md)
- [MySQL锁](docs/Databases/MySQL/mysql-lock.md)
- [MySQL运维相关](docs/Databases/MySQL/mysql-operation-maintenance.md)
- [MySQL数据库设计规范](docs/Databases/MySQL/mysql-specification.md)
- [MySQL事务](docs/Databases/MySQL/mysql-transaction.md)
- [MySQL工作流](docs/Databases/MySQL/mysql-workflow.md)

### 分布式系统与软件设计

- [多云多活架构小结](docs/A-bit-of-everything/cloudy_and_active.md)
- [用 ELK 采集和展示数据库数据](docs/A-bit-of-everything/elk_harvest_mysql_data.md)
- [调试 Logstash 的 Grok 过滤器](docs/A-bit-of-everything/elk_logstash_grok_filter.md)

### 工程工具与环境

- [简单小工具合集](docs/Productivity/easy_tool.md)
- [GitHub 加速终极教程](docs/Productivity/github-ssh-quick.md)
- [Ubuntu 24.04 下的 Go 开发环境调优](docs/Productivity/ubuntu-24-04-joker.md)
- [网络代理配置笔记](docs/Productivity/vpn_config.md)

### 数据库与存储

- [用 Goose 迁移 SQL 文件](docs/A-bit-of-everything/sql_migration_files_and_goose_annotations.md)

### 编程语言 · Go 与 Rust

- [Go 语言规范整理](docs/Golang/go_language_specification.md)

## 2023 年 · 26 篇

### Kubernetes 基础

- [Kubernetes网络](docs/Kubernetes/base/Kubernetes-network.md)
- [Kubernetes-RBAC](docs/Kubernetes/base/Kubernetes-security-RBAC.md)
- [Kubernetes存储](docs/Kubernetes/base/Kubernetes-storage.md)
- [应用生命周期管理](docs/Kubernetes/base/application-lifecycle-management.md)
- [CNI网络概述](docs/Kubernetes/base/cni-network-overview.md)
- [kubectl命令行管理工具](docs/Kubernetes/base/kubectl-easy.md)
- [Kubernetes调度](docs/Kubernetes/base/kubernetes-scheduling.md)
- [kubernetes监控与日志管理](docs/Kubernetes/base/monitoring-logging-cluster.md)

### Kubernetes 安全

- [网络策略的访问控制](docs/Kubernetes/security/access-control-for--network-policies.md)
- [集群强化](docs/Kubernetes/security/cluster-enhancement.md)
- [Ingress配置HTTPS证书安全通信](docs/Kubernetes/security/ingress-https.md)
- [CIS安全基准初探&&Kubernetes安全基准工具kube-bench](docs/Kubernetes/security/kubernetes-frist-csi-kube-bench.md)
- [最小化微服务漏洞](docs/Kubernetes/security/minimizing-microservice-vulnerabilities.md)
- [监控,审计和运行时安全](docs/Kubernetes/security/monitoring-auditing-runtime-security.md)
- [运行环境加固](docs/Kubernetes/security/operation-environmental-reinforcement.md)
- [供应链安全](docs/Kubernetes/security/supply-chain-security.md)

### Kubernetes 问题排查

- [kubeadm初始化k8s证书过期解决方案](docs/Kubernetes/problems/kubeadm-certificate-expiry.md)

### Kubernetes 集群搭建

- [在VMWare中部署你的K8S(1.25.0)集群-kubeadm](docs/Kubernetes/cluster-build/quick-start-k8s-cluster-kubeadm.md)
- [在VMWare中部署一套完整的企业级K8S(1.25.0)集群-kubeadm](docs/Kubernetes/cluster-build/quick-start-k8s-ha-cluster-kubeadm.md)

### 分布式系统与软件设计

- [OAuth2介绍](docs/A-bit-of-everything/oauth2_intr.md)
- [rabbitmq Virtual Hosts 使用](docs/A-bit-of-everything/rabbitmq-virtual-hosts-essays.md)
- [REST API 身份验证方法](docs/A-bit-of-everything/rest_api_authentication_methods.md)
- [稳定性八股文](docs/A-bit-of-everything/stabilization-of-the-eight-essays.md)

### 工程工具与环境

- [正则表达式](docs/Productivity/regxp.md)

### 编程语言 · Go 与 Rust

- [go-kratos 固定本地服务发现](docs/Golang/go-kratos-fix-disp.md)
- [一些性能调优思路的总结](docs/Golang/pprof-think.md)

## 2022 年 · 184 篇

### CodeTop 高频题解

- [三数之和](docs/leetcode/top-apply/3sum.md)
- [字符串相加](docs/leetcode/top-apply/add-strings.md)
- [两数相加](docs/leetcode/top-apply/add-two-numbers.md)
- [买卖股票的最佳时机](docs/leetcode/top-apply/best-time-to-buy-and-sell-stock.md)
- [二分查找](docs/leetcode/top-apply/binary-search.md)
- [二叉树的中序遍历](docs/leetcode/top-apply/binary-tree-inorder-traversal.md)
- [二叉树的层序遍历](docs/leetcode/top-apply/binary-tree-level-order-traversal.md)
- [二叉树中的最大路径和](docs/leetcode/top-apply/binary-tree-maximum-path-sum.md)
- [二叉树的右视图](docs/leetcode/top-apply/binary-tree-right-side-view.md)
- [二叉树的锯齿形层序遍历](docs/leetcode/top-apply/binary-tree-zigzag-level-order-traversal.md)
- [爬楼梯](docs/leetcode/top-apply/climbing-stairs.md)
- [用栈实现队列](docs/leetcode/top-apply/implement-queue-using-stacks.md)
- [相交链表](docs/leetcode/top-apply/intersection-of-two-linked-lists.md)
- [数组中的第K个最大元素](docs/leetcode/top-apply/kth-largest-element-in-an-array.md)
- [环形链表 II](docs/leetcode/top-apply/linked-list-cycle-ii.md)
- [环形链表](docs/leetcode/top-apply/linked-list-cycle.md)
- [最长公共子序列](docs/leetcode/top-apply/longest-common-subsequence.md)
- [最长递增子序列](docs/leetcode/top-apply/longest-increasing-subsequence.md)
- [最长回文子串](docs/leetcode/top-apply/longest-palindromic-substring.md)
- [无重复字符的最长子串](docs/leetcode/top-apply/longest-substring-without-repeating-characters.md)
- [二叉树的最近公共祖先](docs/leetcode/top-apply/lowest-common-ancestor-of-a-binary-tree.md)
- [LRU 缓存](docs/leetcode/top-apply/lru-cache.md)
- [最大子数组和](docs/leetcode/top-apply/maximum-subarray.md)
- [寻找两个正序数组的中位数](docs/leetcode/top-apply/median-of-two-sorted-arrays.md)
- [合并K个升序链表](docs/leetcode/top-apply/merge-k-sorted-lists.md)
- [合并两个有序链表](docs/leetcode/top-apply/merge-two-sorted-lists.md)
- [岛屿数量](docs/leetcode/top-apply/number-of-islands.md)
- [删除排序链表中的重复元素 II](docs/leetcode/top-apply/remove-duplicates-from-sorted-list-ii.md)
- [删除链表的倒数第 N 个结点](docs/leetcode/top-apply/remove-nth-node-from-end-of-list.md)
- [重排链表](docs/leetcode/top-apply/reorder-list.md)
- [反转链表 II](docs/leetcode/top-apply/reverse-linked-list-ii.md)
- [反转链表](docs/leetcode/top-apply/reverse-linked-list.md)
- [K 个一组翻转链表](docs/leetcode/top-apply/reverse-nodes-in-k-group.md)
- [排序数组](docs/leetcode/top-apply/sort-an-array.md)
- [排序链表](docs/leetcode/top-apply/sort-list.md)
- [x 的平方根](docs/leetcode/top-apply/sqrtx.md)
- [字符串转换整数 (atoi)](docs/leetcode/top-apply/string-to-integer-atoi.md)
- [两数之和](docs/leetcode/top-apply/two-sum.md)
- [有效的括号](docs/leetcode/top-apply/valid-parentheses.md)

### Kubernetes 二次开发

- [深入理解声明式API-实践自定义控制器](docs/Kubernetes/developers/controller-crd.md)
- [kubernetes二次开发](docs/Kubernetes/developers/kubernetes-secondary-development.md)

### Kubernetes 基础

- [关于对 Kubernetes 原子调度单位Pod的思考](docs/Kubernetes/base/k8s-atomic-Scheduling.md)
- [kubectl命令行:多集群管理](docs/Kubernetes/base/kubectl-multi-cluster.md)
- [Kubernetes集群的身份验证](docs/Kubernetes/base/kubernetes-authentication.md)
- [Kubernetes 工作原理概述](docs/Kubernetes/base/kubernetes-overview.md)

### Kubernetes 问题排查

- [Helm的安装和使用](docs/Kubernetes/problems/helm-quickstart.md)
- [Kind加载本地镜像失败](docs/Kubernetes/problems/kind-load-docker-image-failure.md)
- [自己动手将谷歌k8s镜像同步到阿里云](docs/Kubernetes/problems/sync-docker-repo.md)

### Kubernetes 集群搭建

- [在Ubuntu上安装Minikube](docs/Kubernetes/cluster-build/minikube.md)

### LeetCode 数组题解

- [组合总和 II](docs/leetcode/array/combination-sum-ii.md)
- [组合总和](docs/leetcode/array/combination-sum.md)
- [从前序与中序遍历序列构造二叉树](docs/leetcode/array/construct-binary-tree-from-preorder-and-inorder-traversal.md)
- [在排序数组中查找元素的第一个和最后一个位置](docs/leetcode/array/find-first-and-last-position-of-element-in-sorted-array.md)
- [缺失的第一个正数](docs/leetcode/array/first-missing-positive.md)
- [四数之和](docs/leetcode/array/four-sum.md)
- [字母异位词分组](docs/leetcode/array/group-anagrams.md)
- [插入区间](docs/leetcode/array/insert-interval.md)
- [跳跃游戏 II](docs/leetcode/array/jump-game-ii.md)
- [跳跃游戏](docs/leetcode/array/jump-game.md)
- [柱状图中最大的矩形](docs/leetcode/array/largest-rectangle-in-histogram.md)
- [盛最多水的容器](docs/leetcode/array/max-area.md)
- [最大矩形](docs/leetcode/array/maximal-rectangle.md)
- [最大子数组和](docs/leetcode/array/maximum-subarray.md)
- [寻找两个有序数组的中位数](docs/leetcode/array/median-of-two-sorted-arrays.md)
- [合并区间](docs/leetcode/array/merge-intervals.md)
- [合并两个有序数组](docs/leetcode/array/merge-sorted-array.md)
- [最小路径和](docs/leetcode/array/minimum-path-sum.md)
- [N 皇后](docs/leetcode/array/n-queens.md)
- [下一个排列](docs/leetcode/array/next-permutation.md)
- [全排列 II](docs/leetcode/array/permutations-ii.md)
- [全排列](docs/leetcode/array/permutations.md)
- [加一](docs/leetcode/array/plus-one.md)
- [删除有序数组中的重复项 II](docs/leetcode/array/remove-duplicates-from-sorted-array-ii.md)
- [删除有序数组中的重复项](docs/leetcode/array/remove-duplicates.md)
- [移除元素](docs/leetcode/array/remove-element.md)
- [旋转图像](docs/leetcode/array/rotate-image.md)
- [搜索二维矩阵](docs/leetcode/array/search-a-2d-matrix.md)
- [搜索旋转排序数组 II](docs/leetcode/array/search-in-rotated-sorted-array-ii.md)
- [搜索旋转排序数组](docs/leetcode/array/search-in-rotated-sorted-array.md)
- [搜索插入位置](docs/leetcode/array/search-insert-position.md)
- [矩阵置零](docs/leetcode/array/set-matrix-zeroes.md)
- [颜色分类](docs/leetcode/array/sort-colors.md)
- [螺旋矩阵 II](docs/leetcode/array/spiral-matrix-ii.md)
- [螺旋矩阵](docs/leetcode/array/spiral-matrix.md)
- [子集 II](docs/leetcode/array/subsets-ii.md)
- [子集](docs/leetcode/array/subsets.md)
- [解数独](docs/leetcode/array/sudoku-solver.md)
- [文本左右对齐](docs/leetcode/array/text-justification.md)
- [最接近的三数之和](docs/leetcode/array/three-sum-closest.md)
- [三数之和](docs/leetcode/array/three-sum.md)
- [接雨水](docs/leetcode/array/trapping-rain-water.md)
- [不同路径 II](docs/leetcode/array/unique-paths-ii.md)
- [有效的数独](docs/leetcode/array/valid-sudoku.md)
- [单词搜索](docs/leetcode/array/word-search.md)

### Linux 系列读书笔记

- [看看书本上的linux系列-1](docs/Linux/look-at-the-book-linux/look-at-the-book-linux-1.md)
- [看看书本上的linux系列-2](docs/Linux/look-at-the-book-linux/look-at-the-book-linux-2.md)
- [看看书本上的linux系列-3](docs/Linux/look-at-the-book-linux/look-at-the-book-linux-3.md)
- [看看书本上的linux系列-4](docs/Linux/look-at-the-book-linux/look-at-the-book-linux-4.md)
- [看看书本上的linux系列-5](docs/Linux/look-at-the-book-linux/look-at-the-book-linux-5.md)
- [看看书本上的linux系列-6](docs/Linux/look-at-the-book-linux/look-at-the-book-linux-6.md)
- [看看书本上的linux系列-7](docs/Linux/look-at-the-book-linux/look-at-the-book-linux-7.md)
- [看看书本上的linux系列-8](docs/Linux/look-at-the-book-linux/look-at-the-book-linux-8.md)

### MySQL 系列

- [日常Mysql的小随记](docs/Databases/MySQL/mysql-simple-record.md)
- [关于MySQL XA事务的隔离级别](docs/Databases/MySQL/mysql-xa.md)

### TiDB 系列

- [TiDB基于代价优化（CBO）实现代码导读](docs/Databases/TiDB/tidb-cbo-guide.md)
- [利用docker compose在单机上玩转TiDB](docs/Databases/TiDB/tidb-docker-compose.md)
- [TiDB初探](docs/Databases/TiDB/tidb-glance.md)
- [TiDB Insert 执行流程图](docs/Databases/TiDB/tidb-insert-overview.md)
- [TiDB SQL Parser 的实现](docs/Databases/TiDB/tidb-sql-parser.md)

### 云原生与服务治理

- [搭建 Dapr 调试环境](docs/Dapr/dapr-k8s-debug.md)
- [容器技术创新漫谈](docs/Docker/container-innovation.md)
- [Docker镜像和容器的导入与导出及迁移](docs/Docker/docker-container-import-export.md)
- [Docker 单机网桥实验](docs/Docker/docker-network-bridge.md)
- [Docker 跨主机 Overlay 实验](docs/Docker/docker-overlay-networks.md)
- [Docker 跨主机路由实验](docs/Docker/docker-route-networks.md)

### 分布式系统与软件设计

- [设计原则、编程规范与重构](docs/A-bit-of-everything/cursory-look-simple.md)
- [HTTP/2 内部分享](docs/A-bit-of-everything/http2.md)
- [OpenResty优点随记](docs/A-bit-of-everything/simple-openresty-record.md)
- [分布式架构的问题与思考](docs/A-bit-of-everything/think-distributed-architecture.md)
- [业务中台与数据中台的关系](docs/A-bit-of-everything/what-center-stage.md)
- [UML 随记](docs/A-bit-of-everything/who-wants-uml.md)

### 初识算法与数据结构

- [排序的时候别虚......临时笔记](docs/A-bit-of-everything/Introduction-to-algorithms/cursory-look-order.md)
- [粗浅的看队列](docs/A-bit-of-everything/Introduction-to-algorithms/cursory-look-queue.md)
- [啊哈?数组](docs/A-bit-of-everything/Introduction-to-algorithms/miss-array-record.md)
- [递归不是乌龟的笔记](docs/A-bit-of-everything/Introduction-to-algorithms/recursion-not-turtle-record.md)
- [来来来,新鲜出炉的AC自动机了解一下](docs/A-bit-of-everything/Introduction-to-algorithms/simple-ac.md)
- [回溯算法的初体验 八皇后 01背包 简单正则匹配](docs/A-bit-of-everything/Introduction-to-algorithms/simple-backtracking-algorithm.md)
- [了解下字符串匹配,初尝BM算法-1](docs/A-bit-of-everything/Introduction-to-algorithms/simple-bm-1.md)
- [了解下字符串匹配,初尝BM算法-2](docs/A-bit-of-everything/Introduction-to-algorithms/simple-bm-2.md)
- [从代码简单看条件变量](docs/A-bit-of-everything/Introduction-to-algorithms/simple-cond.md)
- [写个简易的二分查找树玩玩](docs/A-bit-of-everything/Introduction-to-algorithms/simple-dichotomous-lookup-tree.md)
- [由dijkstra(戴克斯特拉算法)引发的最短路径问题粗糙的实现方法](docs/A-bit-of-everything/Introduction-to-algorithms/simple-dijkstra.md)
- [从背包开始慢慢扒开动态规划的底裤](docs/A-bit-of-everything/Introduction-to-algorithms/simple-dynamic-planning-1.md)
- [动态规划应用—字符纠错(莱文斯坦距离-Levenshtein distance 和 最长公共子串-Longest common substring)](docs/A-bit-of-everything/Introduction-to-algorithms/simple-dynamic-planning-2.md)
- [构建个hash table 玩玩](docs/A-bit-of-everything/Introduction-to-algorithms/simple-hash-table.md)
- [写一个heap了解一下堆排序](docs/A-bit-of-everything/Introduction-to-algorithms/simple-heap-order.md)
- [贪心算法指导下的应用Huffman(霍夫曼)编码,构建霍夫曼树](docs/A-bit-of-everything/Introduction-to-algorithms/simple-huffman.md)
- [写个简易LRU玩玩](docs/A-bit-of-everything/Introduction-to-algorithms/simple-lru.md)
- [一个关于细胞的小问题的推导](docs/A-bit-of-everything/Introduction-to-algorithms/simple-minor-issues.md)
- [抄个别人的左倾红黑树玩玩](docs/A-bit-of-everything/Introduction-to-algorithms/simple-red-black-trees.md)
- [构建一个跳表玩玩](docs/A-bit-of-everything/Introduction-to-algorithms/simple-skiplist.md)
- [栈的恰逢其用](docs/A-bit-of-everything/Introduction-to-algorithms/simple-stack-record.md)
- [麻痹,脑壳儿有点炸裂,动态规划先不深入了,来点拓扑排序压压惊](docs/A-bit-of-everything/Introduction-to-algorithms/simple-topological-sorting.md)
- [简单Trie树的实现](docs/A-bit-of-everything/Introduction-to-algorithms/simple-trie-tree.md)
- [简单的想想递归和迭代](docs/A-bit-of-everything/Introduction-to-algorithms/think-recursion-iteration.md)

### 实验与随笔

- [给程序员的健身锻炼指南](docs/A-bit-of-everything/programmer-workout.md)
- [搭建自己的简易Blog](docs/Play/easy-online-blog.md)
- [Windows 上的 Hyperledger Fabric开发配置](docs/Play/hyperledger-fabric-wsl.md)
- [构建深度学习环境](docs/Play/python-cuda-opencv.md)
- [通过Docker快速搭建一个nginx](docs/Play/static_resource_server.md)
- [如何在自定义对象上训练YOLOv5](docs/Play/train-yolov5-cuda-custom.md)
- [在win10的wsl2搭建DNF来爽一爽](docs/Play/wsl2-dnf.md)

### 工程工具与环境

- [在win10的wsl2固定ip](docs/Play/wsl2-bind-ip.md)
- [Git Feature Branch Workflow](docs/Productivity/github-workflow.md)
- [Linux Shell 随记](docs/Productivity/linux-general-commands.md)
- [VS Code 配置](docs/Productivity/vscode.md)
- [Windows 与 Linux 的 SSH 免密登录](docs/Productivity/windows-linux-ssh-nopassword.md)
- [WSL2 快速搭建开发环境](docs/Productivity/wsl2-dev.md)

### 操作系统随记

- [哈?操作系统 临时笔记-1](docs/Linux/linux-temp-record/linux-temp-record-1.md)
- [哈?操作系统 临时笔记-2](docs/Linux/linux-temp-record/linux-temp-record-2.md)

### 数据库与存储

- [从RadonDB看新型数据库中间件的特性](docs/Databases/radondb.md)
- [关系数据库查询处理基础知识扫盲](docs/Databases/rdbms-fundamental.md)

### 系统原理与性能分析

- [为用户授予 sudo 权限](docs/A-bit-of-everything/Introduction-to-algorithms/sudo.md)
- [Linux 进程启动](docs/Linux/How-to-on-starting-processes.md)
- [从开发角度看DNS](docs/Linux/dns.md)
- [用 Ftrace 观察内核](docs/Linux/ftrace.md)
- [使用GDB调试Linux内核](docs/Linux/gdb-kernel-debugging.md)
- [Linux内核参数的配置方法](docs/Linux/linux-kernel-parameter.md)
- [Linux TCP队列相关参数的总结](docs/Linux/linux-tcp-queue.md)
- [进程ID及进程间的关系](docs/Linux/pid.md)
- [浅尝进程线程的创建和对应关系](docs/Linux/processes-threads-create-map.md)
- [用 PSI 监控服务器资源](docs/Linux/psi.md)
- [初窥cache一角](docs/Linux/simple-glimpse-of-cache.md)
- [应用关闭后占用端口时间过长的问题](docs/Linux/time-wait.md)
- [终端、终端模拟器与伪终端](docs/Linux/tty-pty-shell.md)
- [使用USE Method分析系统性能问题](docs/Linux/use-method.md)

### 编程语言 · Go 与 Rust

- [Cond 和 Once](docs/Golang/cond-once.md)
- [Go语言的引用类型](docs/Golang/go-reference-types.md)
- [Golang error处理实践](docs/Golang/golang-error-handling.md)
- [Mutex 基础](docs/Golang/mutex-base.md)
- [Mutex 扩展操作](docs/Golang/mutex.md)
- [用 Go 实现 Promise](docs/Golang/promise.md)
- [Go 编译打包工具](docs/Productivity/compile-and-package.md)
- [WSL2 下的 Rust 开发环境](docs/Rust/wsl2-vscode-dev.md)
