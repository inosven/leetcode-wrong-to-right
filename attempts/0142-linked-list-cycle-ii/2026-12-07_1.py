# LC 142 Linked List Cycle II
# https://leetcode.com/problems/linked-list-cycle-ii/
# 日期: 2026-12-07 | 章节: 链表 | 结果: B | 用时: 10min（三刷）

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow=fast=head
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
            if slow is fast:
                break
        if slow is not fast:
            return -1

        p = head
        while slow:
            if slow is p:
                return p
            slow = slow.next
            p = p.next
