class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        ans = 0
        def depth(node):
            nonlocal ans
            if not node:
                return 0
            leftd = depth(node.left)
            rightd = depth(node.right)

            d = max(leftd, rightd) + 1 
            ans = max(ans, leftd + rightd)
            return d
        depth = depth(root)
        return ans
