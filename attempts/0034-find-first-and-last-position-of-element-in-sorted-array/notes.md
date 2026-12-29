# LC 34 Find First and Last Position of Element in Sorted Array

## 2026-12-28 · C · 10min（新题；二分找边界模板第一道；Quan 在 logger 那边做的）

- lc教练先讲了 5 分钟 lower_bound 模板（左闭右开 `[lo, hi)`，`lo < hi`，`hi = mid`）。
- Quan 的代码没贴到我这边，没有 attempt 文件。据 logger 记录：C，10 分钟，最后看了左闭右开 lower_bound 的答案。
- 参考解：solutions/lower-bound-half-open.py，对拍 20000 组一致。
- invariant：`lo` 左边都 `< x`，`hi` 及右边都 `>= x`；结束时 `lo == hi` 就是分界线。
- 复杂度：O(log n) / O(1)。
- 数据放大：数据在磁盘上按块有序时，先在块索引上二分定位块，再在块内二分。
- 口诀：先定区间，`[lo, hi)` 配 `lo < hi` 和 `hi = mid`；最后一次出现 = 第一个 `>= target+1` 的位置减一。
