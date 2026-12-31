# LC 26 Remove Duplicates from Sorted Array

https://leetcode.com/problems/remove-duplicates-from-sorted-array/

## 2026-12-30 · B · 10min（清单外，Quan 自评 B）

- 读写双指针，代码对：对拍 20000 组一致。
- invariant：`nums[0, left)` 是去重结果，`nums[left-1]` 是保留的最后一个；有序 → 不同即新数。
- 和 283 对比：这里复制就行（k 后面无所谓），283 要交换。
- `left = 1` 依赖 n ≥ 1（题目保证）。
- 推广：比 `nums[left-1]` → LC 80 改成 `left-2`、初始 2。
- 口诀：read 扫全数组，write 指下一个要写的位置；条件决定写不写，题意决定复制还是交换。
