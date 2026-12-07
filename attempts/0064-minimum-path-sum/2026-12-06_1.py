# LC 64 Minimum Path Sum
# https://leetcode.com/problems/minimum-path-sum/
# 日期: 2026-12-06 | 章节: 动态规划 | 结果: B | 用时: 15min（第一次做，两版：二维 / 一维）

# 第 1 版：二维
class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        # dp[i][j] 经过i j 的最小path 值
        rows = len(grid)
        cols = len(grid[0])
        dp = [[0] * cols for _ in range(rows)]

        dp[0][0] = grid[0][0]
        for i in range(1,rows):
            dp[i][0] = dp[i-1][0] + grid[i][0]
        for j in range(1,cols):
            dp[0][j] = dp[0][j-1] + grid[0][j]

        for r in range(1,rows):
            for j in range(1,cols):
                dp[i][j] = min(dp[i-1][j] + grid[i][j],dp[i][j-1] + grid[i][j])
        
        return dp[rows-1][cols-1]


# 第 2 版：一维
class Solution2:
    def minPathSum(self, grid: list[list[int]]) -> int:
        # dp[i][j] 经过i j 的最小path 值
        rows = len(grid)
        cols = len(grid[0])
        dp = [0] * cols

        dp[0] = min(grid[:,0])

        for i in range(1,rows):
            for j in range(1,cols):
                dp[j] = min(dp[j] + grid[i][j],dp[j-1] + grid[i][j])
        
        return dp[cols-1]
