# LC 787 Cheapest Flights Within K Stops

## 2026-12-27 · B · 15min（新题；Zoox 题单；12-28 清单 ① 的新题，Quan 自己挑了这道，12-27 周日提前做）

- 口述：否，直接贴代码。手跑：否。
- 方法：按层 BFS，每层 = 多坐一段航班，最多扩展 k+1 层；全局 `minD` 剪枝（新价钱更低才入队）。
- 代码原样运行：三个例子 700 / 200 / 500，与限轮 Bellman-Ford 对拍 20000 组一致，没有 bug。
- 结果是 Quan 自评 B（原因没说）。
- 这不是 Bellman-Ford：BF 每轮松弛所有边，并且要从上一轮的副本读（否则一轮会连着走好几段）；这份代码只扩展上一层刚更新的点，是按层 BFS（带层数上限的 SPFA）。
- 为什么全局 `minD` 剪枝不会剪掉答案：层数单调增加，先写进 `minD[v]` 的路径段数不多于后来的；后来的价钱不更低，就被先前那条支配。
- 复杂度：每层最多松弛 E 条边，时间 O((k+1)·E)，空间 O(n + E)。
- 改进：`stop = k` 没用到，删掉；`from collections import deque` 在 LC 上自动有，本地要写。
- 数据放大：图很大、k 很大时，换 Dijkstra，状态是 (cost, node, stops)，堆按 cost 出，stops > k+1 的不扩展。
- 口诀：限段数的最短路，要么按层 BFS，要么 Bellman-Ford 跑 k+1 轮且每轮读副本。
