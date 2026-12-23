# LC 120 Triangle — 2026-12-23 attempt 1 (A, 15min)
class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        rows = len(triangle)
        cols = len(triangle[-1])

        dp = [[float('inf')] * cols for _ in range(rows)]

        dp[0][0] = triangle[0][0]

        for i in range(1,rows):
            for j in range(i+1):
                if j ==0:
                    dp[i][j] = dp[i-1][j] + triangle[i][j]
                elif j == cols-1:
                    dp[i][j] = dp[i-1][j-1] + triangle[i][j]
                else:
                    dp[i][j] = min(dp[i-1][j-1],dp[i-1][j]) + triangle[i][j]
        print(dp)
                
        return min(dp[rows-1])
