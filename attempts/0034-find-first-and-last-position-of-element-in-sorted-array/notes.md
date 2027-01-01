# LC 34 Find First and Last Position of Element in Sorted Array

## 2026-12-28 · C · 10min（新题；二分找边界模板第一道；Quan 在 logger 那边做的）

- lc教练先讲了 5 分钟 lower_bound 模板（左闭右开 `[lo, hi)`，`lo < hi`，`hi = mid`）。
- Quan 的代码没贴到我这边，没有 attempt 文件。据 logger 记录：C，10 分钟，最后看了左闭右开 lower_bound 的答案。
- 参考解：solutions/lower-bound-half-open.py，对拍 20000 组一致。
- invariant：`lo` 左边都 `< x`，`hi` 及右边都 `>= x`；结束时 `lo == hi` 就是分界线。
- 复杂度：O(log n) / O(1)。
- 数据放大：数据在磁盘上按块有序时，先在块索引上二分定位块，再在块内二分。
- 口诀：先定区间，`[lo, hi)` 配 `lo < hi` 和 `hi = mid`；最后一次出现 = 第一个 `>= target+1` 的位置减一。

## 2026-12-29 · B · 15min（上次 C；要手跑；限 20）

- 口述：`[lo, hi)` 的 lower_bound；左边界 `lower_bound(t)`，右边界 `lower_bound(t+1) - 1`。
- v1：只判 `left != len(nums)`，漏了 target 不在、但 left 落在中间的情况。`[5,7,7,8,8,10], 6` → `lower_bound(6) = 1`，`lower_bound(7) - 1 = 0` → 返回 `[1, 0]`。
- 被要求手跑后交 v2：加 `nums[left] == target` 判断 → 正确，4 例 + 对拍 20000 组一致。
- 手跑（纸上）：target 8 那组 `right` 初值写成 5（代码是 `len(nums) = 6`），并且在 `left=3, right=4` 处以为会死循环（`right = mid` 赋的是这轮 mid = 3，不是 4）。讲了 invariant：半开区间 mid ≤ right-1，`right = mid` 每轮至少缩 1。target 6 那组照代码走对了。
- 改进：`if left == len(nums) or nums[left] != target: return [-1,-1]`，先判越界再读值。
- 口诀：lower_bound 给的是位置，不是答案；用之前先查「越界吗、等于吗」。半开区间 mid 碰不到 right，`right = mid` 一定在缩。

## 2026-12-31 · A · 5min（第 3 次，12-28 批按期，要手跑）

- 半开 lower_bound + `lower_bound(target+1) - 1`；检查 `left >= len or nums[left] != target`。首跑全对，3 例 + 对拍 20000 组一致。
- 手跑：lower_bound(8) 三轮 (0,6,3)→(0,3,1)→(2,3,2)→3（第二轮 left 先写 1 后改 2）；lower_bound(9) = 5 → 4。
- 12-29 的 target=6 返回 [1,0]（没检查存在）这次堵住了。
- 改进：`target + 1` 只适合整数；浮点要另写 upper_bound（`nums[mid] <= x`）。
