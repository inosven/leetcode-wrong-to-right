# LC 206 Reverse Linked List

## 2026-11-23 · B · 5min

- 贴上来的版本正确（作为 LC 143 重排链表"反转后半段"的前置练习）。
- invariant：pre 是已反转部分的头，cur 是未反转部分的头；先存 nxt 再改 cur.next（先读后改）。
- 复杂度：O(n) / O(1)。迭代已最优；递归版 O(n) 栈空间，长链表有递归深度问题。
- 递归版（同一次）：老毛病，`reverse(cur,nxt)` 漏了 `return`，新头只在最深层返回，中间层丢掉 → 整体返回 None。反例 [1,2]。改 `return reverse(cur,nxt)`。
- 口诀：递归的答案在最底下，每一层都要 return 把它传上来。递归版 O(n) 栈，Python 不优化尾递归。

## 2026-12-09 · B · 5min（三刷）

- 提交版（迭代）与注释的递归版都正确，各与 2000 组随机链表对拍一致。递归版这次写了 `return reversenode(cur, nxt)`，11-23 的漏 return 没再犯。
- 卡点：一开始用往前看的三个指针 cur / cur.next / cur.next.next，忘了 pre。反转的那句是 `cur.next = 前一个`，单链表走不回去，只能边走边存 → pre。
- 手跑：手跑了。
- 判断法：先写出要执行的赋值 `cur.next = ?`，右边要谁就存谁（往后接要 pre，防丢要 nxt）。
- 口诀：反转要指回去，就必须有人记住"回去"是哪儿：pre。先存后改，先挪 pre 再挪 cur。
- 复杂度：迭代 O(n) / O(1)；递归 O(n) 栈，n ≤ 5000 在 Python 会 RecursionError。数据放大：分段各自原地反转，再按逆序首尾相接，每台机器只传两个指针。

## 2026-12-14 · A · 15min（四刷）

- 迭代版正确：先存 nxt → 改 cur.next → 挪 prev → 挪 cur。
- 手跑：是，提交前手跑自己找出一个 bug 并改掉（具体哪处未说明），符合 A 的条件。
- 复杂度：O(n) / O(1)。
