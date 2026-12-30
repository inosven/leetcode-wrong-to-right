# LC 253 Meeting Rooms II

https://leetcode.com/problems/meeting-rooms-ii/ （会员题）

题目：`intervals[i] = [start, end]`，求最少几间会议室能开完所有会。end 是开区间：10 点结束、10 点开始可以共用一间。
例：`[[0,30],[5,10],[15,20]]` → 2；`[[7,10],[2,4]]` → 1。1 ≤ n ≤ 10^4，0 ≤ start < end ≤ 10^6。

## 2026-12-29 · C · 30min（新题；要手跑）

- 先讲了 5 分钟扫描线模板（拆 ±1 事件、排序、扫 cur 的最大值；同一时刻先 -1）。
- 追问"是不是贪心射气球的思路"：不是。452 问最少几个点盖住所有区间（越重叠越好，按 end 贪心）；253 问同时最多几个重叠（越重叠越糟）。反例 `[[1,2],[1,2],[1,2]]`：箭 1，房 3。
- v1/v2：只用一个 `rightend` 和只增的 `ans`，代码写 `if start > rightend: ans += 1`（与口述"start 早于 rightend 才加房"相反）。签名是 LC 2402 的 `mostBooked(self, n, meetings)`；`sorted(meetings key=...)` 少逗号。
  - 手跑（纸上）：照想法走，不是照代码走；例 1 自己算出 ans = 3 也没停下来。
- v3：改成 `<` 和 `min`，例子都对，但**思路错**：一个数只能记一间房的结束时间。反例 `[[1,3],[2,4],[3,5],[4,6]]` → 3（期望 2）：[3,5] 复用后 rightend = 5，B 房 4 点空出来的信息被覆盖，[4,6] 被迫开新房。对拍 20000 组错 490。
- v4：rightend 改成 list（每间房一格），但 `right = max(...)` 只改循环变量，不改 list；`ans += 1` 无条件 → 永远返回 n。
- v5：手跑自己发现"需要 flag：所有房都没空才开新房"。代码边遍历边 remove/append 同一个 list。讲了 flag 和 for…else（用无关例子）。
- v6：`for i in rightend` 的 i 是值不是下标；`return ans` 但 ans 已删。
- v7：`range(len(rightend))`、`return len(rightend)`，手跑 `[[1,5],[5,8]]` 照代码走对了。只剩 `sorted` 少逗号 → SyntaxError。修后 5 例对、与扫描线对拍 20000 组一致。
- signal：问"同一时刻最多几个区间重叠"（会议室、同时在线）→ 扫描线 ±1 或最小堆存结束时间；问"最少几个点盖住所有区间"→ 按 end 贪心（452）。
- 复杂度：v7 O(n · 房间数)，最坏 O(n²)；堆 / 扫描线 O(n log n)；时间范围小可差分数组 O(n + T)。
- 改进：`max(rightend[i], meeting[1])` 恒等于 `meeting[1]`；list 换最小堆只看堆顶。
- 口诀：只记一个边界，只能管一间房；找空房，找到就 break，找不到才开新的。

## 2026-12-30 · B · 15min（第 2 次，C 后第 1 天；最小堆版；要手跑）

- 先交了房间列表版（不在清单，没手跑，不计分）：`lamda` 拼错；`append(meetings[0][1])` 在 sort 前；`elif meeting[0] < all(rightends)`：all 返回 bool，而且"全满"在循环内判断 → 应用 flag，循环外 append。修后对拍 20000 组一致。
- 最小堆版思路对（堆顶 = 最早空出的房间，连它都不空就开新房）。3 处实现错：
  1. `heapq.heappush(rightends)` / `heappush(meetings[0][1])` 少一个参数 → TypeError。
  2. `rightends[-1]`：堆顶是 `[0]`。例 3 照代码跑返回 4。
  3. `else: rightends.append(...)` 破坏堆序；反例 `[[12,25],[12,17],[20,25]]` → 3（应为 2）。只修 2 时对拍错 6063/20000。
- 手跑：有，照代码走，但记不清堆顶是 `[0]` 还是 `[-1]`（`[3,4]` 那步拿 3 比，代码是 `[-1]` = 4）。（Quan 更正）
- 全修后 3 例 2/1/2，对拍 20000 组一致。
- 复杂度：每次 heapify O(n) → O(n²)；改进 `heapq.heapreplace(rightends, meeting[1])` → O(n log n)。
- 口诀：堆顶看 `[0]`；进出堆只用 heapq 的函数。
