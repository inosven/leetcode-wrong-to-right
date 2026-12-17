# LC 106: closed intervals [l, r] on both arrays + value -> global inorder index.
# Left:  in [in_l, root_pos-1],  post [post_l, post_l+L-1]
# Right: in [root_pos+1, in_r],  post [post_l+L, post_r-1]   (L = root_pos - in_l)
# Time O(n), space O(n).
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def buildTree(self, inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
        ntoi = {}
        for i in range(len(inorder)):
            ntoi[inorder[i]] = i

        def build(in_l, in_r, post_l, post_r):
            if in_l > in_r:
                return None
            root_val = postorder[post_r]
            root = TreeNode(root_val)
            root_pos = ntoi[root_val]
            left_size = root_pos - in_l
            root.left = build(in_l, root_pos - 1,
                              post_l, post_l + left_size - 1)
            root.right = build(root_pos + 1, in_r,
                               post_l + left_size, post_r - 1)
            return root

        n = len(inorder)
        return build(0, n - 1, 0, n - 1)
