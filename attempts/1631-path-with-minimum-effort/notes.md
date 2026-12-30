# LC 1631 Path With Minimum Effort

## 2026-12-09 · B · 15min（新题，first）

- 口述思路跳过了，直接写代码。
- 第 1 版（定义错）：堆 + 弹出最小的框架对，但
  1. 第一个出错点：没有 visited → (0,0)/(0,1) 来回压入弹出，`[[1,2,3]]` 跑 20 万次 pop 不停。
  2. `effort += eff`：路径 effort 是路上**最大**一步，不是累加；而且加的是所有弹出元素（混着不同分支），不是某一条路径。加了 visited 也得 2（应 1）。
- 正确定义：dist[格子] = 起点到它所有路径中"路上最大一步"的最小值。
- 第 2 版（看了修改后重写）：visited + `max`，正确；弹出时没查 visited 仍对（终点被弹出前，最优路径的下一步一直在堆里且 ≤ 答案，所以所有弹出 ≤ 答案），代价是旧条目重扫邻居；`for dc, dr` 名字反了（方向对称不影响）。与暴力对拍 3000 组一致。
- 追问：
  - "这是 BFS 吗？" BFS 用队列按层；堆按这一步边权排 = Prim；堆按整条路代价排 = Dijkstra。
  - Dijkstra 版：松弛 `max(d, step)` 代替 `d + w`；max 也满足"往前走代价不减"，所以弹出即确定。
  - 以为自己写的是 A*：A* 的 key = g（起点到这里的代价）+ h（到终点的估计），这版没有 h，key 也不是 g。
- 手跑：手跑了。
- signal：路径代价 = 路上最大一步、求最小 → 瓶颈路径：Dijkstra(max) / Prim(MST 上的路径) / 二分答案 + BFS / 并查集。
- 口诀：队列是 BFS；堆按这一条边排是 Prim，堆按整条路排是 Dijkstra；Dijkstra 换合并方式就换一类题，`+` 最短路，`max` 瓶颈路。
- 复杂度：O(RC log RC) / O(RC)。数据放大：10⁴×10⁴ 堆会到 4·10⁸ 项 → 二分答案 + BFS 只要一个 visited 位图，可按行分块多机。

## 2026-12-13 · B · 15min（二刷）

- 这次直接写 Dijkstra（松弛 max(cur_eff, step)）+ visited，"终点到堆顶就停"也成立；12-09 的累加 effort 没再犯。想写 A* 但想不出启发函数（12-09 讲过：瓶颈路径没有有用的不高估 h，h=0 即 Dijkstra）。
- 实现错 ×5：
  1. 第一个出错点：`heap[0][2]`，元素只有两项 → IndexError。
  2. `columns` 未定义（应 cols）。
  3. `nc = cur_r + dc` 应 cur_c（网格行列混用，老毛病）。
  4. 循环里 `cur_eff = max(cur_eff, ...)` 覆盖外层变量，后一个邻居带上前一个的边权。反例 [[1,2],[9,9]] 得 8（应 7）。
  5. `return heap[0]` 应 `heap[0][0]`。
  另：`for dc, dr` 仍写反（方向对称无影响）。
- 改后与暴力对拍 3000 组一致。
- 手跑：否。
- 口诀：循环里算新值用新名字，别覆盖循环外的状态；网格题逐个核对 r 配 dr、c 配 dc。

## 2026-12-14 · B · 15min（三刷，改了多轮）

- 想写 Dijkstra，第 1 版写成了 Prim 堆（push 单条边权）+ 全局 max：
  1. 全局 `max_effort` 在 push 阶段（遍历邻居时）更新 → 没走过的边也算进答案。[[1,10],[2,3]] 得 9（应 1）。
  2. 没 abs → [[5,1]] 得 0（应 4）。
- 中间版：max 挪到 pop 后对了，但先 `visited = True` 再 `if visited: continue` → 永远 continue；后来顺序改对，又留着循环前 `visited[0][0] = True` → 起点被跳过，返回 None。visited 时机混用（BFS 的 push 时标 + Dijkstra 的 pop 时查）。
- Quan 的疑问："这题像带回溯，但我每步是贪心的" → heap 本身就是回溯：push 只是看到，pop 才是选中，可以跳到任意分支的边界。pop 顺序是区域扩张顺序不是路径；要路径就 pop 时记 parent 再倒推。
- 最终版：Dijkstra，push `max(cur_eff, 这一步)`，while 条件"终点成堆顶就停"，返回 heap[0][0]。与 Prim 版随机对拍 5000 组一致。
- heap[0][0] 什么时候是答案：heap 里存路径值（Dijkstra）时是；存单边权（Prim）时不是。
- Prim vs Dijkstra 只差一行：push 时带不带 cur（路径值 vs 这一步）。1631 是瓶颈路径，MST 上的路径恰好最优，所以 Prim + 全局 max 也对；743 求和 Prim 就错。
- 手跑：是（给了两个小输入后照着走；print 出了 pop 顺序）。
- 口诀：全局 max 在 pop 时更新，路径 max 跟着元素 push 时传；visited 只有一个时机，选一个贯彻到底；push 带不带 cur 是 Dijkstra 和 Prim 的分界。
- 复杂度：O(RC log RC) / O(RC)。改进：常规写法 pop 后判终点 return；dist 剪枝少 push。
- 数据放大：二分答案 + BFS（省内存）；或边排序 + union-find 加到起终点连通。

## 2026-12-16 · B · 15min（四刷）

- v1：Prim 堆（push 单步边权）却 `return eff` → 返回最后一步边权。`[[1,10,11]]` 得 1（应 9）。`maxeff` 在 push 时更新但没用上。
- 手跑：是，纸上 `[[1,10],[2,3]]`（碰巧对，返回 1）每步 pop/push 与代码一致；第二个 `[[1,10,11]]` 自己发现应返回路径最大而不是 eff —— 手跑起作用。
- Quan 先提 `return maxeff`：但 maxeff 在 push 时更新，`[[1,10],[2,3]]` 会得 9（12-14 同一 bug）。
- v2（Quan 自己的改法）：maxeff 挪到 pop 后更新 → Prim + 全局 max，正确（与 Dijkstra 对拍 2 万组）。小问题：更新写在 `if visited: continue` 前，过期元素也参与（不影响：过期元素 pop 时是堆最小，下一个真选中的边不比它小）；语义上放 continue 后。
- 口诀：push 带不带 eff 是 Dijkstra 和 Prim 的分界；全局 max 只在 pop（选中）时更新。
- 复杂度：O(RC log RC) / O(RC)。面试优先 Dijkstra（push `max(eff, step)`），通用；Prim + max 只对瓶颈题成立。
- 数据放大：二分答案 + BFS 位图；或边排序 + union-find 到起终点连通。

## 2026-12-30 · B · 10min（第 5 次，要手跑）

- 思路对：Dijkstra，弹出时标 visited，到终点 return。上次的"max 该在 pop 后更新"没再犯。
- 实现错 2 处：
  1. `effort = max(effort, ...)` 在 for 里覆盖了弹出的 effort → 兄弟邻居读到前一个邻居的代价（状态泄漏）。`[[1,2],[9,3]]` 返回 8（应为 1）。
  2. 高度差没 `abs`：`[[3],[1]]` 返回 0（应为 2）。
- 手跑：`[[1,2],[9,3]]`，但方向按"右、下"跑，代码是"上、下、左、右"→ 没跑出覆盖。
- 追问"走过的点不会再走，为啥要新变量"：泄漏发生在同一次 pop 的 4 个兄弟邻居之间，不是跨 pop。
- 修后对拍 5000 组一致。改进：加 minEffort 表剪枝；或二分答案 + BFS。
- 口诀：弹出来的值是 for 的常量，算邻居用新变量；高度差先 abs；手跑方向按 directions 顺序。
