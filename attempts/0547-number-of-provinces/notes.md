# LC 547 Number of Provinces

https://leetcode.com/problems/number-of-provinces/

## 2026-12-29 · B · 15min（清单外，logger 给的可选题；22:00 前）

- 先问"BFS 还是并查集"：都行；静态邻接矩阵两者都是 O(n²)；边一条条加进来（如 LC 1101）时用并查集。
- 写的是并查集（size 按秩 + 路径压缩），建图和 count 对。
- 实现错：`union` 里比较 size、挂接、累加都用了节点 a、b，不是根：`if size[a] > size[b]: swap`、`father[b] = roota`、`size[b] += size[a]; size[a] = size[b]`。另外交换后把大的挂到小的下面，方向反了。
- 反例（穷举最小）：n=4，边 (0,1),(0,2),(0,3),(1,2)，期望 1，返回 0。第 3 次 union 时 b=0 不是根（根是 2），`father[0]=3` 把 0 从 2 底下摘走，2 成了孤立的根；之后 (1,2) 被当成两组又合并一次，count 多减。
- 修：先 find，比较根的 size，`father[rootb] = roota`，`size[roota] += size[rootb]`。与 BFS 对拍 20000 组一致。
- 改进：这题只用路径压缩就够，size 可以不要。数据放大：n = 10^5 时递归 find 会超栈深度，改迭代。
- 口诀：find 完再动手，挂根不挂点。
