# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:

        def build(inorder,postorder):
            if len(postorder) ==0:
                return None
            mid = postorder[-1]
            mid_pos_inorder = inorder.index(mid)
            mid_node = TreeNode(val=mid)
            left_inorder = inorder[:mid_pos_inorder]
            right_inorder = inorder[mid_pos_inorder+1:]
            left_postorder = postorder[:mid_pos_inorder]
            right_postorder = postorder[mid_pos_inorder:-1]
            left_tree = build(left_inorder, left_postorder)
            right_tree = build(right_inorder, right_postorder)
            mid_node.left = left_tree
            mid_node.right = right_tree
            return mid_node
        return build(inorder, postorder)
