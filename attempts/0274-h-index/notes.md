# LC 274 H-Index

## 2026-12-17 · A · 10min（新题；Zoox tier 1）

- 全对（与暴力对拍 3 万组）。排序后从小到大扫，`citation < maxh` 就 `maxh -= 1`。
- 手跑：是，纸上 [3,0,6,1,5] 三轮（0<5、1<4、3<3✗）与代码一致；[0] 没跑。
- 口述：写前又跳过；被要求补的 invariant 和复杂度也没答，讲解里给出。
- invariant：比较第 i 篇时 maxh = n − i（剩下的篇数）；citation < maxh → 这 maxh 篇里至少这篇不够 → h ≠ maxh，减 1；首次 citation ≥ maxh → 剩下 maxh 篇都 ≥ maxh，h 成立，之后不变。
- signal：h 指数 → h ≤ n；排序后数"剩下几篇"，或按引用数计数（>n 截到 n）。
- 口诀：h 不会超过 n；排序后从小往大扫，凑不够就把 h 减 1。
- 复杂度：O(n log n) / O(1)。
- 改进：首次 ≥ 时直接 return；计数排序 O(n)（solutions/counting.py）；二分 h。
- 数据放大：各机交回 cnt[0..N]，主机按位相加后从大往小扫。
