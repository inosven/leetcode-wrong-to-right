# LC 206 Reverse Linked List
# https://leetcode.com/problems/reverse-linked-list/
# 日期: 2026-12-09 | 章节: 链表 | 结果: B | 用时: 5min（三刷）
# 提交版正确（迭代；递归版注释保留）。B：中途想用 cur / cur.next / cur.next.next，忘了 pre。

class Solution:
    def reverseList(self, head):
        # def reversenode(pre,cur):
        #     if not cur:
        #         return pre
        #     nxt = cur.next
        #     cur.next = pre
        #     return reversenode(cur,nxt)
        # return reversenode(None,head)

        pre = None
        cur = head

        while cur:
            nxt = cur.next
            cur.next = pre

            pre = cur
            cur = nxt

        return pre
