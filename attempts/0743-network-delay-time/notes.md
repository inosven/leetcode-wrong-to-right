# LC 743 Network Delay Time

## 2026-12-08 · C · 20min（新题，first）

- 口述思路的洞（写代码前补上）：返回值说成 `min(dist)`，应为 `max(dist)`，有 inf 返回 -1；把"挑点"和"松弛邻居"混成一步；以为每步只在当前点的邻居里挑最小，实际是全局候选池（堆）的最小。
- 版本 1（Dijkstra 堆）：正确，与 Bellman-Ford 对拍 5000 组一致。弹出后 `if visited[cur]: continue` 放对位置。手跑：手跑了，代码本身没有 bug 可抓。
- 版本 2（队列 = SPFA）：正确。不能加 visited：队列按入队顺序弹，弹出时 dist 不一定最终，变小了要重新入队。反例 1→3 w10, 1→2 w1, 2→3 w1, 3→4 w1：锁住 3 会让 dist4 停在 11（应 3）。
- 追问整理：
  - 入堆 = 报价（暂定），出堆 = 拍板；同一个点可进堆多次，只拍板一次，过期报价弹出时扔（`visited` 或 `val > minDist[cur]`）。
  - Dijkstra 是贪心（非负权 ⇒ 绕路更长）；Bellman-Ford 是 DP（`dp[i][v]` = 最多 i 条边），不是暴力。负权边 Dijkstra 会错：1→2 w2, 1→3 w3, 3→2 w-2。
  - SPFA ≈ 去掉 visited 的 BFS。
- 复杂度：Dijkstra 堆 O(E log E) / O(n+E)；数组版 O(n²)；Bellman-Ford O(n·E)；SPFA 最坏 O(n·E)。
- 口诀：入堆是报价，出堆是拍板；挑的是全局前线的最小，不是当前点邻居的最小。
- 数据放大：图放不下一台机器 → 按点分片，每轮各片松弛、交换边界 dist，直到不变（Pregel / Bellman-Ford 风格），放弃 Dijkstra 的全局顺序。
