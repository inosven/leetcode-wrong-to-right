# LC 684 Redundant Connection

https://leetcode.com/problems/redundant-connection/

## 2026-12-29 · B · 15min（清单外，logger 给的可选题；含并查集模板练习）

- v1：先单独写并查集模板，3 处实现错：
  1. `parent = [i+i for ...]`，应为 `[i for ...]`。
  2. `self.find(parent[x])` 少 `self.` → NameError。
  3. `self.parent[x] = rooty` 挂点不挂根（和 547 同一个错）。n=3：union(0,1)、union(0,2) 后 parent = [2,1,2]，isSame(1,2) = False。
- v2：LC 684。口述：按顺序加边，两端已同组 → 这条边冗余。模板三处都改对；首跑全过，例子 `[2,3]`、`[1,4]` 对，与暴力（从后往前删边看是否成树）对拍 5000 组一致。
- 为什么返回第一条成环边就是答案：只多一条边 → 只有一个环；环上边按输入顺序加，最后一条才闭合环，正是"输入中最后出现的冗余边"。
- 成绩：Quan 两段合记 B 15min。
- 改进：n = len(edges)；union 返回 bool，`if not uf.union(a, b): return [a, b]`（Kruskal 写法，01-02 的 1584 用得上）。
- 口诀：find 完再动手，挂根不挂点；两端已同根，这条边就多余。
