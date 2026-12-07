# LC 64 Minimum Path Sum — 2D DP
# dp[i][j] = min path sum from (0,0) to (i,j), both cells included
# Time O(mn), Space O(mn)


class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        dp = [[0] * cols for _ in range(rows)]

        dp[0][0] = grid[0][0]
        for i in range(1, rows):          # first column: only from above
            dp[i][0] = dp[i - 1][0] + grid[i][0]
        for j in range(1, cols):          # first row: only from the left
            dp[0][j] = dp[0][j - 1] + grid[0][j]

        for i in range(1, rows):
            for j in range(1, cols):
                dp[i][j] = grid[i][j] + min(dp[i - 1][j], dp[i][j - 1])

        return dp[rows - 1][cols - 1]


if __name__ == "__main__":
    print(Solution().minPathSum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]))  # 7
    print(Solution().minPathSum([[1, 2, 3], [4, 5, 6]]))             # 12
