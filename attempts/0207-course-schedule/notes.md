# LC 207 Course Schedule

https://leetcode.com/problems/course-schedule/

## 2026-12-29 · B · 15min（做过，first 否；可免手跑；限 10）

- 思路：Kahn 拓扑排序。一个 list 同时当图和入度表（`indegrees[b]` 存 a），空的入队，弹出一门就从所有 list 里 remove 它。
- 4 处实现错（按首个出错点）：
  1. `indegrees[prerequisites[1]].append(prerequisites[0])` 漏 `[i]` → IndexError / TypeError。
  2. `if len(indegree) == 0: start.append(i)` 放在 `if course in indegree` 外面 → 每弹一门，所有空 list 都再入队 → 死循环。
  3. `Ture` 拼错。
  4. `all(indegrees) == 0` 和 `else -1`：要判"每个 list 都空"，返回 bool。
- 全修后 3 例 True / False / True，与标准 Kahn 对拍 5000 组一致。
- 方向：存的是 `indegrees[b].append(a)`，等于反向图拓扑排序；判环不受影响，但 LC 210 要顺序时会反。
- 复杂度：每弹一门扫所有 list，O(V·(V+E))。Quan 自己指出：拿 graph 当入度表用，所以慢。标准：`graph[b]` + 整数 `indeg[a]`，O(V+E)。
- 首跑报错，没说自信免手跑，记 B。
- 口诀：入队只在「刚变成 0」的那一刻，写在减的那一行下面。

## 2026-12-29 · B · 10min（第 2 次，清单外；标准邻接表 + 整数入度）

- 按上午讲的标准写法重写：`graph[bi].append(ai)` + 入度数组 + Kahn，O(V+E)。
- 3 处错：
  1. `indegrees = [] * numCourses` → `[]`，IndexError（应为 `[0] * numCourses`）。
  2. `range(indegrees)` → TypeError（应为 `range(len(...))`）。
  3. 定义错：`indegrees[bi] += 1`，应为 `indegrees[ai]`（边 bi → ai，箭头指向 ai；下面减的也是 ai）。修 1、2 后 `2, [[1,0]]` 返回 False。
- 全修后 4 例对，对拍 5000 组一致。
- 改进：`if len(q) == 0: return False` 多余；最后可改为 `taken == numCourses`。
- 口诀：入度加在箭头指向的那头；加和减要落在同一个点上。
