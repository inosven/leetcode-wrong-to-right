class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        # dp[j] = min path sum from (i, j) down to the bottom row
        dp = triangle[-1][:]
        for i in range(len(triangle) - 2, -1, -1):
            for j in range(i + 1):
                dp[j] = min(dp[j], dp[j + 1]) + triangle[i][j]
        return dp[0]
