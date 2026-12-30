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

## 2026-12-09 · B · 15min（二刷）

- Dijkstra 骨架全对（堆、弹出跳过、松弛、取 max）。两处实现错，都是变量名混淆：
  1. 第一个出错点：建图 `graph[ui].append((wi, ui))` 应 `vi` → 边全指回自己，n>1 一律 -1。反例 `[[1,2,1]], n=2, k=1` 得 -1（应 1）。
  2. `visited[node] = False` 应 `True` → 跳过永不触发；严格 `<` + 非负权所以结果仍对，但旧条目重扫邻居，复杂度退化。
- 只改 1 / 两处都改，均与 Bellman-Ford 对拍 3000 组一致。
- 手跑：没手跑。一条边的例子手跑就能抓到 bug 1。
- 口诀：建图那一行对着题目读一遍——"从 u 到 v"，存的是 v。
- 复杂度：O(E log E) / O(n + E)。改进：用 `if val > minDist[node]: continue` 代替 visited；`for ui, vi, wi in times`。数据放大：只求单终点时弹出即 return。

## 2026-12-13 · B · 15min（三刷）

- 骨架（建图方向、堆、松弛）对；12-09 的 ui/vi、visited 写反没再犯。实现错 ×4：
  1. 第一个出错点：`graph = [] * (n+1)` 还是 `[]` → IndexError（可变对象初始化，老毛病）。
  2. `minDist = [0] * (n+1)` 应 INF（定义了 INF 没用）→ 永不松弛，返回 0。
  3. `while heapq:`（模块，恒真）应 `while heap:` → 空堆 heappop IndexError（变量名混淆）。
  4. 不可达没返回 -1。
- 弹出没跳过旧条目（对但慢）。改后（含 `if weight > minDist[node]: continue`）与 Bellman-Ford 对拍 3000 组一致。
- 追问：这是 Dijkstra（堆）；换 deque 是 SPFA。visited 只有 Dijkstra 能用（永久确定）；Bellman-Ford 不用，SPFA 的 in_queue 只是"现在在队里"、可反复进出（负权例 1→2 w2、1→3 w3、3→2 w−2）。
- 手跑：是，但跑的是改后的第 2 版（纸上：minD 初始 inf、graph、弹 (0,1) 后 minD[2]=1、heap (1,2)），在提交之后；第 1 版没跑（最小输入 [[1,2,1]] 第一步就能抓到 ①②）。
- 口诀：dist 初始 INF 只有起点 0；二维列表用推导式；循环写变量 heap 不是模块 heapq。

## 2026-12-30 · B · 10min（五刷，Quan 自评 B；要手跑）

- 提交前问初始化：草稿 `graph = [] * (n+1)` 又是 12-13 的同一个错（`[] * k` 还是 `[]`），讲后改成推导式。
- 最终代码首跑全对：3 例 2 / 1 / -1，与 Bellman-Ford 对拍 20000 组一致。
- 手跑错：只跑了 while 第一轮（pop (0,2) → heap [(1,1),(1,3)]）就停，结论"minD[4] 是 inf，返回 -1"。继续弹 (1,3) 才会松弛 3→4，minD[4]=2，返回 2。
- 按规则首跑全对可记 A；Quan 自评 B（手跑算错）。
- 改进：弹出后 `if dist > minDist[node]: continue`（不加也对，因为松弛用的是 minDist[node]，只是旧条目白扫出边）；return 可改为 `ans = max(minDist[1:])` 再判 inf。
- 追问：对拍为什么用 Bellman-Ford → 独立算法才能抓到同类错，慢没关系。
- 口诀：手跑 while 要跑到条件为假，堆空才算完；`*` 只复制括号里的元素。
