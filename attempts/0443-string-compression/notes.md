# LC 443 String Compression

## 2026-11-29 · B · 15min（两版，新题）

- 第 1 版：定义错。读写指针思路对，但"当前组从哪开始、有几个"没定义清：count = 0 写在内层循环里（第一个出错点，count 恒为 1）；和写指针 chars[left] 比较；`right < n-1` 漏最后一个；写 int 不写 str；只拆两位；count == 1 也写；外层 for 无意义；返回 left-1。官方示例 1 → ['a',1,'b',1,'c',1]。
- 第 2 版（按骨架重写）：实现错 ×2。
  - ① 内层仍比较 `chars[write]`，应比较 `ch`。["a","a","a","b"] → IndexError；示例 1 碰巧每组 2 个，write 恰好等于 read。
  - ② count == 1 也写 '1'，write 追上并覆盖 read。["a","b"] → IndexError。改 `if count > 1`。
- invariant：write <= read（一组压缩后不变长）。
- 口诀：比较用存下来的值，不用会被改写的位置；原地写前确认写指针追不上读指针。
- 复杂度：O(n) / O(1)。数据放大：分块并行时边界会切开同一组，每块返回首尾组的（字符, 个数），合并时同字符相加（同 LC 121 摘要合并）。
