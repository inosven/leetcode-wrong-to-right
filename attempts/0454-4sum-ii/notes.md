# LC 454 4Sum II

## 2026-11-14 · A · 15min

- 代码正确，O(n²)。
- invariant：`count[s]` = 从 nums1、nums2 各取一个和为 s 的取法数；左右配对用乘法原理 `c * count2[-s]`。
- 小问题：`defaultdict(int)` 和 `.get(s,0)+1` 重复，二选一，直接 `count[s] += 1`。
- 查询用 `.get(-s, 0)` 而不是 `[]`：defaultdict 的 `[]` 会插入新 key，边遍历边查同一个字典时会 RuntimeError。
- 口诀：四数拆两两，存和的次数，查相反数，次数相乘。

## 2026-11-19 · A · 10min

- 结果正确，O(n²)。问"为什么慢"：常数大。
  1. 存 `(i,j)` 下标列表，但只用 `len()` → n² 个 tuple + list；只问个数就存 `defaultdict(int)` 计数。
  2. `sumtoi[target]` 在 defaultdict 上查找会插入空 list，最多多插 n² 个 key；改 `.get(target, 0)`。
- 复杂度下界：两两分组 O(n²) 已是最优，1+3 分组是 n³。
- 口诀：只问个数就只存个数；用 defaultdict 查找时要用 `.get`，不要用 `[]`。

## 2026-12-09 · B · 10min（三刷）

- 思路全对（2+2 分组，前两个和计数，后两个查相反数）。实现错（老毛病：传错变量）：`nums2[i]` 应 `nums2[j]`。示例 1 得 4（应 2）；n=1 时 i=j 测不出。
- 改后与 O(n⁴) 暴力对拍 3000 组一致。
- 手跑：手跑了，没发现 typo。
- 口诀：内层循环里每个下标对一遍是哪层的变量；能 `for x in nums` 就别用下标。
- 复杂度：O(n²) / O(n²)。改进：直接迭代值；`ans += sum2.get(target, 0)`。数据放大：n=10⁵ 时 n²=10¹⁰，按和 mod m 两边分桶（分布式 hash join）。
