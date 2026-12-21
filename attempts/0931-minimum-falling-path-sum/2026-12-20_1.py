class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        # dp[i][j] 到达i，j的最小值
        rows = len(matrix)
        cols = len(matrix[0])
        dp = [float('inf')] * cols
        for j in range(cols):
            dp[j] = matrix[0][j]
        
        ans = [float('inf')] * cols
        for i in range(1,rows):
            for j in range(cols):
                if j == cols-1:
                    up = dp[j]
                    left = dp[j-1]
                    minval = min(up,left) + matrix[i][j]
                elif j == 0:
                    up = dp[j]
                    right = dp[j+1]
                    minval = min(up,right) + matrix[i][j]
                else:
                    up = dp[j]
                    left = dp[j-1]
                    right = dp[j+1]
                    minval = min(up,left,right) + matrix[i][j]
                ans[j] = minval
            dp = ans
        return min(dp)
