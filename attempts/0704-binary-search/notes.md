# LC 704 Binary Search

## 2026-12-28 · B · 5min（清单外，二分模板练习；easy，不计 A 率，不进 1/3/7）

- 讲完 LC 34 的 lower_bound 模板后自己练的左闭右开写法。没口述，没手跑。
- 代码原样运行全对（例子、空数组、单元素），对拍 20000 组一致。结果按 Quan 自评记 B。
- 三件事一致：`right = n`（开）、`left < right`、`right = mid`。
- 和 lower_bound 的区别只在相等那支：704 `return mid`；lower_bound 相等也 `right = mid`，继续往左收。
- 复杂度：O(log n) / O(1)。
