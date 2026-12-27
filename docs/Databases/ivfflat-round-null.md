# matrixone-rs 开发笔记：向量索引查遍了所有簇，怎么还少一行？

上一篇我写了 [GROUP BY 怎么认出 ABS(1) 和 1](../../docs/Databases/group-by-constant-folding.md)。那次在 Rust 内核里多算了一步，认出两种写法可以共用一个分组结果。这周在 [matrixone-rs](https://github.com/fangyuan468/matrixone-rs) 里碰到的事刚好反过来。两种写法看着很像，我得让执行器把它们分开。

```sql
SELECT id, ROUND(l2_distance(v, '[0]'), 1) AS d
FROM sample_vec
ORDER BY d LIMIT 3;
```

我只想把距离保留一位小数，按这一列排个序。表里一共三行，修复前用向量索引探测一簇却只查出一行。调大搜索范围，变成两行。第三行呢？

## 把数据缩到一眼就能看完

我给这次复测造了两条一维向量，外加一条还没有生成向量的记录。这里的 `[0]` 是查询向量，L2 距离在这个例子里就是数轴上离原点有多远。

想复现的话，按[项目说明](https://github.com/fangyuan468/matrixone-rs/tree/b31ed46f9dc3138bc4141c27761bc592ee93a851#docker-快速开始)启动隔离测试实例，连到 `default` 空库，在同一个 MySQL 客户端会话里依次执行下面几段 SQL。下文会建索引、建快照和更新示例数据，每版都用一个新的临时数据目录。

```sql
CREATE TABLE sample_vec (
    id INT PRIMARY KEY,
    v VECF32(1)
);
INSERT INTO sample_vec VALUES (1, '[1.04]'), (2, '[9.96]'), (3, NULL);

SELECT id, ROUND(l2_distance(v, '[0]'), 1) AS d
FROM sample_vec
ORDER BY d LIMIT 3;
```

先记下没有索引时的结果。这个版本的 `mors` 做普通升序排序时把 `NULL` 放在前面。第三行没有向量，算出来的距离也是 `NULL`。查询里没写要过滤它，所以它排第一。

| id | 原始向量 | d |
| ---: | --- | ---: |
| 3 | NULL | NULL |
| 1 | `[1.04]` | 1 |
| 2 | `[9.96]` | 10 |

接着建一个 IVFFlat 索引。可以把它理解成先把向量分成几堆，查询时按距离挑几堆，进到选中的堆里再比较每条向量。这里用 `LISTS=2` 分两簇，`probe_limit` 控制一次最多探测几簇。

```sql
CREATE INDEX vi USING ivfflat ON sample_vec(v) LISTS=2;
SET probe_limit=1;

SELECT id, ROUND(l2_distance(v, '[0]'), 1) AS d
FROM sample_vec
ORDER BY d LIMIT 3;

SET probe_limit=2;

SELECT id, ROUND(l2_distance(v, '[0]'), 1) AS d
FROM sample_vec
ORDER BY d LIMIT 3;
```

## 调大探测范围，只能补回其中一行

我从公开仓库分别取了[修复前的版本](https://github.com/fangyuan468/matrixone-rs/commit/164b8414c508e033b88d6c95e590806aa6fd1580)和[这次修复](https://github.com/fangyuan468/matrixone-rs/commit/b31ed46f9dc3138bc4141c27761bc592ee93a851)，在本机各自构建了 `mors`。我用 MySQL 客户端在两个独立的临时实例里跑了上面的 SQL。下表只记返回的 id，顺序和客户端看到的一样。

| 按 d 排序 | 修复前 `164b8414` | 修复后 `b31ed46f` |
| --- | --- | --- |
| 没建索引 | 3、1、2 | 3、1、2 |
| 探测一簇 | 1 | 3、1、2 |
| 探测两簇 | 1、2 | 3、1、2 |

只看中间那行，很容易把原因归到近似检索上。只搜离原点最近的一簇，远一点的向量没找回来，讲得通。

最后一行才让我把这件事拆开看。id 2 在另一簇里，扩大范围能找回来。id 3 压根没进过任何一簇。

```text
表里的三行                 旧版本从索引取到的候选

id 1   [1.04] ── 近的一簇 ── 探测一簇就能找到
id 2   [9.96] ── 远的一簇 ── 探测两簇才能找到
id 3   NULL   ── 没有条目 ── 两簇都查完也找不到
```

在 Rust 里看[索引读取向量值的地方](https://github.com/fangyuan468/matrixone-rs/blob/b31ed46f9dc3138bc4141c27761bc592ee93a851/crates/kernel/src/ivfflat.rs#L238-L251)，遇到 `NULL` 就返回 `None`。一个没有向量的记录，确实没法计算它和哪个簇的中心更近。麻烦出在上游，这条 SQL 为什么会让向量索引先决定哪些行有资格参加排序？

## 只改 ORDER BY，结果又少了

用修复后的版本，保留同样的输出列、同样的两簇和同样的 `LIMIT`，把排序依据从别名 `d` 换回原始距离。

```sql
SELECT id, ROUND(l2_distance(v, '[0]'), 1) AS d
FROM sample_vec
ORDER BY l2_distance(v, '[0]') LIMIT 3;
```

分别设置 `probe_limit=1` 和 `probe_limit=2` 再执行这条查询，探测一簇得到 id 1，探测两簇得到 id 1、2。两条 SQL 的输出列完全一样。只看 `SELECT` 里有没有 `ROUND`，很容易猜错执行路径。

- `ORDER BY d` 展开别名以后，最外层函数是 `ROUND`。这版引擎按普通 SQL 表达式求值、排序、分页。
- `ORDER BY l2_distance(...)` 直接按距离排序。在这个满足索引条件的例子里，执行器仍然可以先用 IVFFlat 选出候选行，等输出时再把距离四舍五入。

把 `ORDER BY d` 写成完整的 `ORDER BY ROUND(l2_distance(v, '[0]'), 1)` 再跑一遍。两种探测范围下都返回 3、1、2，别名这条路也对上了。

## 修复的关键是少拆一层

[选执行路径的代码](https://github.com/fangyuan468/matrixone-rs/blob/b31ed46f9dc3138bc4141c27761bc592ee93a851/crates/kernel/src/ivfflat.rs#L1367-L1393)先找到排序项。如果它是别名，就去投影列表取回对应的表达式，再交给 `distance_expression` 判断。

旧实现遇到 `ROUND` 会顺着第一个参数继续找，最终看到里面的 `l2_distance`，便认为可以按原始距离取候选。等 SQL 算完外面的 `ROUND`，候选里已经没有 id 3 了。

[改完以后的判断](https://github.com/fangyuan468/matrixone-rs/blob/b31ed46f9dc3138bc4141c27761bc592ee93a851/crates/kernel/src/ivfflat.rs#L1180-L1197)仍然会去掉括号，到函数这层就停。普通括号不影响值，`ROUND` 却是用户放在排序键上的一次运算。这里不再替它猜测能不能省掉。

这也解释了为什么我特意选了 1.04 和 9.96。它们舍入以后相差很远，连并列都没有。只要候选里少了那条 `NULL`，结果就已经错了。

## 快照里，三行都在也会错

我给有索引的那张表留了个快照，然后给 id 3 补上向量。查当前表，能看到新填的值。查快照，应该看到刚才的三行。

```sql
CREATE SNAPSHOT sample_saved FOR TABLE default sample_vec;
UPDATE sample_vec SET v='[5]' WHERE id=3;

SELECT id, ROUND(l2_distance(v, '[0]'), 1) AS d
FROM sample_vec
ORDER BY d LIMIT 3;

SELECT id, ROUND(l2_distance(v, '[0]'), 1) AS d
FROM sample_vec {snapshot='sample_saved'}
ORDER BY d LIMIT 3;
```

查当前数据，两版都返回 1、3、2。查快照就不同了。

| 读取快照 | 第一行 | 第二行 | 第三行 |
| --- | --- | --- | --- |
| 修复前 | 1 | 2 | 3 |
| 修复后 | 3 | 1 | 2 |

旧版能读到 id 3 的旧值，距离仍然是 `NULL`，只是把它放到了最后。这里要查的是[历史读取如何决定 NULL 的位置](https://github.com/fangyuan468/matrixone-rs/blob/b31ed46f9dc3138bc4141c27761bc592ee93a851/crates/kernel/src/ivfflat.rs#L1142-L1178)。它和选索引的代码共用同一个距离表达式判断，之前也把 `ROUND` 拆掉了，误用了直接距离的空值后置规则。

这组结果挺适合提醒我自己，验排序时如果把两份结果按主键排好再比，就会亲手把这个错误消掉。

## 还得防着把索引整个关了

要是所有查询都退回普通排序，开头那条 SQL 也能通过。所以我还回头看了[执行路径测试](https://github.com/fangyuan468/matrixone-rs/blob/b31ed46f9dc3138bc4141c27761bc592ee93a851/crates/kernel/src/execute/route_tests.rs#L1590-L1642)。它在测试里数了一下实际解码的索引条目。准备语句时计数为零，执行直接距离查询时应该读到条目，排序键外面套了 `ROUND` 时则不应该读。

[项目设计记录](https://github.com/fangyuan468/matrixone-rs/blob/b31ed46f9dc3138bc4141c27761bc592ee93a851/docs/adr/0153-transactional-ivfflat.md#L6-L13)里用的是 `[1]`、`[10]` 和 `NULL`，和我这次用小数向量跑出的结果一致。和 MatrixOne 的对照见[公开兼容性记录](https://github.com/fangyuan468/matrixone-rs/blob/b31ed46f9dc3138bc4141c27761bc592ee93a851/docs/compatibility.md#L7-L29)。

这次我只在两版 `mors` 上复测了文中的 SQL，没重跑解码计数测试和带过滤、翻页的[集成用例](https://github.com/fangyuan468/matrixone-rs/blob/b31ed46f9dc3138bc4141c27761bc592ee93a851/crates/kernel/tests/integration/ivfflat.rs#L390-L426)。普通排序可能要读更多行，这个三行实验没测它在大表上的代价。

以后再遇到向量检索少返回几行，我会先拿着缺失的 id 查两件事。它有没有对应的索引条目？用户写的排序表达式，允许我先把其他行排除掉吗？这次的 id 2 和 id 3，刚好让这两个问题有了不同的答案。
