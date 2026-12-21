# matrixone-rs 开发笔记：GROUP BY 怎么认出 ABS(1) 和 1？

最近我在完善 [matrixone-rs](https://github.com/fangyuan468/matrixone-rs)，一个用 Go 接 MySQL 协议、用 Rust 做数据库内核的项目。把查询往统一的向量化执行路径上迁时，有一批以前能直接查的 SQL 开始报分组错误。

我从[当时的回归用例](https://github.com/fangyuan468/matrixone-rs/blob/13c4c07e980599c9698ef4824eddc48d7b3a7217/crates/kernel/tests/integration/predicate_subqueries.rs#L3613-L3642)里挑了一条。把列名和数据换成四笔订单，问题就剩下这么一点。

```sql
SELECT bin_no + 1 AS label, COUNT(*) AS n
FROM bins
GROUP BY bin_no + ABS(1)
ORDER BY label;
```

报错说 `bins.bin_no` 必须出现在 `GROUP BY` 里，或者用聚合函数包起来。

我第一眼也觉得奇怪，第三行不就写着 `bin_no` 吗？后来顺着 Rust 里的绑定逻辑往下走，才发现一个更值得问的问题。**聚合完成以后，第一行的加法还需要再算一遍吗？**

## 先在 mors 里跑一遍

`mors` 是这个项目的单机程序。下面的例子可以按[仓库里的启动说明](https://github.com/fangyuan468/matrixone-rs#docker-快速开始)连上服务后，在同一个 MySQL 客户端会话里运行。用临时表就够了。

```sql
CREATE TEMPORARY TABLE bins (
    id INT PRIMARY KEY,
    bin_no INT
);
INSERT INTO bins VALUES (1, 0), (2, 0), (3, 3), (4, NULL);

SELECT bin_no + 1 AS label, COUNT(*) AS n
FROM bins
GROUP BY bin_no + ABS(1)
ORDER BY label;
```

这次我在本机用 [`52323d8a` 对应的 mors](https://github.com/fangyuan468/matrixone-rs/commit/52323d8ab95b2791e9dad6ffb1fddf61d338794c) 复测，开头那个问题已经修好了。两个结果列都是 `BIGINT`。

| label | n |
| --- | ---: |
| NULL | 1 |
| 1 | 2 |
| 4 | 1 |

接下来只把第三行的 `ABS(1)` 换成 `CAST(1 AS UNSIGNED)`，第一行还写 `bin_no + 1`。又能看到那条错误了。

```text
20302 (HY000)
column "bins.bin_no" must appear in the GROUP BY clause
or be used in an aggregate function
```

这一次是我希望保留下来的反例。两个表达式都能算出数字 1，为什么只认其中一个？

## 找到那个本来可以直接读的结果

看 [`group.rs` 里的 bind_references](https://github.com/fangyuan468/matrixone-rs/blob/13c4c07e980599c9698ef4824eddc48d7b3a7217/crates/kernel/src/execute/compile/group.rs#L29-L83)。把这条查询简化一下，分组算子交给上层的是两样东西，算好的分组键和每组的计数。单独的 `bin_no` 没有作为分组列输出。

如果能确认投影里的 `bin_no + 1` 就是那个分组键，直接读第一列就完事了。代码里[找到相同表达式后，将引用指向分组结果的位置](https://github.com/fangyuan468/matrixone-rs/blob/13c4c07e980599c9698ef4824eddc48d7b3a7217/crates/kernel/src/execute/compile/group.rs#L106-L134)，也就省去了再找原始箱号的麻烦。

难点在于，刚解析出来的两棵表达式树确实长得不一样。

```text
SELECT      加法 ─┬─ bin_no
                  └─ 1

GROUP BY    加法 ─┬─ bin_no
                  └─ ABS ─ 1
```

整个加法没匹配上，继续往下处理就会碰到落单的 `bin_no`。报错里那个看起来莫名其妙的列名，正好告诉我丢了哪一步。

## 明明已经有常量折叠，为什么还要改绑定

我起初觉得这事应该归优化器管。反正 `ABS(1)` 早晚要算成 `1`，让它顺手做掉就好了。

翻回[这次改动的设计记录](https://github.com/fangyuan468/matrixone-rs/blob/13c4c07e980599c9698ef4824eddc48d7b3a7217/docs/adr/0197-unify-vector-executor-p3c1.md#L61-L67)，问题出在「早晚」两个字上。

早先直接执行时，有条路径先折叠部分常量，再比较分组表达式。预处理要提前给客户端返回列信息，走到这里时还没做那次折叠。后来分组引用检查挪到执行折叠之前，原先靠执行顺序碰巧通过的查询就暴露出来了。**分组检查一旦拒绝查询，后面的优化器就没有出场机会了。**

当时分组比较里已经能单独处理整数加减乘。再塞一个 `ABS` 很容易，后面还有 `CAST`、`CASE`、字符串函数。写到最后，我就得在分组绑定里再养一套标量求值器。

## 这次改了哪两处

我把[修复提交](https://github.com/fangyuan468/matrixone-rs/commit/13c4c07e980599c9698ef4824eddc48d7b3a7217)里的关键动作拆成两步。

**第一步，给比较单独留一份副本。** [`IdentityBinder::identity`](https://github.com/fangyuan468/matrixone-rs/blob/13c4c07e980599c9698ef4824eddc48d7b3a7217/crates/kernel/src/execute/compile/group.rs#L186-L194) 复制原表达式，随后在[遍历副本时](https://github.com/fangyuan468/matrixone-rs/blob/13c4c07e980599c9698ef4824eddc48d7b3a7217/crates/kernel/src/execute/compile/group.rs#L222-L236)尝试简化常量。整个 `bin_no + ABS(1)` 依赖输入列，不能提前算。走到右边的 `ABS(1)`，才有机会把这一小棵树换成整数。两侧都这样处理，函数写在 `SELECT` 里也能比较。

**第二步，把求出来的值再交给类型系统看一次。** [`expr.rs` 里的求值和字面量转换](https://github.com/fangyuan468/matrixone-rs/blob/13c4c07e980599c9698ef4824eddc48d7b3a7217/crates/kernel/src/execute/compile/expr.rs#L231-L288)由比较与执行共用。比较时先推导原来的类型，算出值，尝试写回一个 SQL 字面量，再推导这个字面量的类型。前后类型一致，才采用替换。

拿开头两种写法对照，差别就出来了。

| 待比较的部分 | 写成普通整数 1 会怎样 | 这次的选择 |
| --- | --- | --- |
| `ABS(1)` | 保留原来的有符号整数类型 | 可以替换 |
| `CAST(1 AS UNSIGNED)` | 丢掉无符号类型 | 保留原表达式 |

保留原表达式以后，它仍然可以跟完全相同的写法匹配。这里放弃的只是把它和普通整数 1 当成同一个键。

还有一个挺实际的限制。准备一条 SQL，不能让客户端等着数据库把任意大的常量表达式都算完。这版[候选检查](https://github.com/fangyuan468/matrixone-rs/blob/13c4c07e980599c9698ef4824eddc48d7b3a7217/crates/kernel/src/execute/compile/expr.rs#L101-L124)给单次判断设了 64 个节点、8 层深度和 1024 字节的字面量预算。超出限制就放弃这次简化。它们约束的是这一步的工作量，和整条 SQL 允许写多长是两回事。

## 我为什么把同一条 SQL 跑三遍

最初的差异就出在准备和执行的先后顺序上，所以这次我把同一组数据分别送进直接查询、SQL 的 `PREPARE / EXECUTE` 和 Go 客户端的二进制预处理。比如第二条路可以在刚才的会话里这样试。

```sql
PREPARE s FROM
  'SELECT bin_no + 1 AS label, COUNT(*) AS n
   FROM bins GROUP BY bin_no + ABS(1) ORDER BY label';
EXECUTE s;
DEALLOCATE PREPARE s;
```

下面是这次本地复测的 7 条查询。表里只写相对开头那条 SQL 的变化。两种预处理入口的结果一致，所以放在同一列。

| 写法 | 直查 | 两种预处理 |
| --- | --- | --- |
| 原样使用 `ABS(1)` | 返回上面三行 | 准备成功，结果相同 |
| 改成普通整数 `1` | 同上 | 同上 |
| 内层算好编号，外层只按编号分组 | 同上 | 同上 |
| 改用 `COUNT(bin_no)` | NULL 组计数变成 0 | 准备成功，结果相同 |
| 分组改成 `ABS(-2)`，投影不变 | 20302 | 准备时报 20302 |
| 分组改成 `CAST(1 AS UNSIGNED)`，投影不变 | 20302 | 准备时报 20302 |
| 两边都加 `CAST(999 AS TINYINT)` | 1690 | 准备成功，执行时报 1690 |

我最在意最后一行。两边写得完全一样，能找到同一个分组键。至于 999 塞不进这个类型，这版引擎会在执行时报越界。如果在比较副本上试算失败，就直接把错误扔给正在准备语句的客户端，错误码可能一模一样，报错的时机已经变了。

## 还有个兼容性问题

matrixone-rs 以 MatrixOne 为兼容参照。那如果参照版本也拒绝原写法，我怎么判断这次该不该放行？

[项目当时的兼容性记录](https://github.com/fangyuan468/matrixone-rs/blob/13c4c07e980599c9698ef4824eddc48d7b3a7217/docs/compatibility.md#L8)里有 38 条这一类的查询。固定版本的 MatrixOne 拒绝了原写法，拆成两层以后可以执行。matrixone-rs 修复后，三种入口的结果和分层写法一致。下面是这次四笔订单对应的对照查询。

```sql
SELECT label, COUNT(*) AS n
FROM (
    SELECT bin_no + ABS(1) AS label
    FROM bins
) AS numbered
GROUP BY label
ORDER BY label;
```

拆开后，外层只看一列，绕过了这次要验证的表达式匹配。四笔订单可以手算，再拿分层查询核对，最后检查哪些错误必须继续报。这里的 38 条来自当时的项目记录，我这次在本机重跑的是上表 7 条、共 21 次入口对照。

以前看到两条 SQL 结果一样，我一般就往下走了。现在给 `mors` 写这类回归，我还会把「在哪一步报错」也写进断言。毕竟有的客户端只发了准备请求，连第一行数据都没打算读。
