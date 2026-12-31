# LC 283 Move Zeroes

https://leetcode.com/problems/move-zeroes/

## 2026-12-30 · B · 10min（清单外）

- 思路：write 找 0，read 找它后面的非 0，换位。思路对，实现错 2 处：
  1. `nums[write] = nums[read]` 是复制不是交换 → 0 丢失（`[0,1]` → `[1,1]`）。
  2. read 走到 n 后没判断就 `nums[read]` → IndexError（`[1]`、`[0]` 都越界）。guard 没紧挨着它保护的操作。
- 修后（`if read >= n: break` + temp 交换）对拍 20000 组一致。
- 提交后 1512ms / beats 5%：read 每轮从 write + 1 重置 → O(n²)。改成 read 放循环外、只往前推 → O(n)。
- 口诀：挪元素用交换不用复制；指针找完先判越界再访问；双指针 O(n) 的前提是都不回头。
