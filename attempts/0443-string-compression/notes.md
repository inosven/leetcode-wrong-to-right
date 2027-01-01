# LC 443 String Compression

## 2026-11-29 · B · 15min（两版，新题）

- 第 1 版：定义错。读写指针思路对，但"当前组从哪开始、有几个"没定义清：count = 0 写在内层循环里（第一个出错点，count 恒为 1）；和写指针 chars[left] 比较；`right < n-1` 漏最后一个；写 int 不写 str；只拆两位；count == 1 也写；外层 for 无意义；返回 left-1。官方示例 1 → ['a',1,'b',1,'c',1]。
- 第 2 版（按骨架重写）：实现错 ×2。
  - ① 内层仍比较 `chars[write]`，应比较 `ch`。["a","a","a","b"] → IndexError；示例 1 碰巧每组 2 个，write 恰好等于 read。
  - ② count == 1 也写 '1'，write 追上并覆盖 read。["a","b"] → IndexError。改 `if count > 1`。
- invariant：write <= read（一组压缩后不变长）。
- 口诀：比较用存下来的值，不用会被改写的位置；原地写前确认写指针追不上读指针。
- 复杂度：O(n) / O(1)。数据放大：分块并行时边界会切开同一组，每块返回首尾组的（字符, 个数），合并时同字符相加（同 LC 121 摘要合并）。

## 2026-12-01 · A · 15min（二刷）

- 一次全对（和 groupby 参考对拍 2 万组，含 100+ 长的组）。
- invariant：write ≤ read（每组至少 1 个字符，写出 1 + len(str(count)) ≤ count 个），所以覆盖写不会踩到还没读的字符。
- 复杂度：O(n) / O(1)（str(count) 最多 4 位）。改进：`for ch in str(count)` 代替下标循环；if 体缩进 3 格要统一成 4 格。
- 数据放大：分块各自压缩，相邻块边界同字符的组要合并计数（块返回首尾字符和计数）。

## 2026-12-31 · B · 10min（A 复查没过）

- v1 思路错：dict 按字符汇总，不是按连续段（`aba` → `a2b`）；没原地写 chars；`range(len(chars[1:]))` 从 0 起 → 首字符多数一次、末字符漏（`ab12` 得 `a2b11`）。
- 讲信号后 v2 重写读写双指针（while 一次跳一段），对拍 20000 组一致。可删：`if read-1 >= 0`（恒真）、`if n <= 1`。
- 追问 for 版：read 逐格走，走到段尾（`read == n-1 or chars[read+1] != chars[read]`，短路顺序不能反）写入，`anchor` 记段头。已加到 solutions/for-anchor.py。
- 口诀：连续段用双指针找边界，不用 dict；原地写靠 write ≤ read（写入长度 ≤ 段长）。
