class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        # dp[j] = min falling path sum ending at (previous row, j)
        n = len(matrix)
        dp = matrix[0][:]
        for i in range(1, n):
            ans = [0] * n          # a new list every row: dp must stay untouched while this row is built
            for j in range(n):
                best = dp[j]
                if j > 0:
                    best = min(best, dp[j - 1])
                if j < n - 1:
                    best = min(best, dp[j + 1])
                ans[j] = best + matrix[i][j]
            dp = ans
        return min(dp)
