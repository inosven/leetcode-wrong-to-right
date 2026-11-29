# LC 543 Diameter of Binary Tree
# https://leetcode.com/problems/diameter-of-binary-tree/
# 日期: 2026-11-28 | 章节: 二叉树 | 结果: B | 用时: 10min

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # 经过这点的 diameter = depth of left + right
        maxD = 0

        def depth(node):
            nonlocal maxD
            if not node:
                return 0
            leftd = depth(node.left)
            rightd = depth(node.right)
            d = max(leftd+rightd) +1
            maxD = max(d,maxD)
            return d

        d = depth(root)
        return maxD
