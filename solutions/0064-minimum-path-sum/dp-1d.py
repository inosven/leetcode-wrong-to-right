# LC 64 Minimum Path Sum — 1D rolling DP
# After row i is processed, dp[j] = min path sum from (0,0) to (i,j).
# Before updating, dp[j] is the cell above; dp[j-1] is already this row's left cell.
# Time O(mn), Space O(n)


class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        dp = [0] * cols

        dp[0] = grid[0][0]
        for j in range(1, cols):          # row 0: only from the left
            dp[j] = dp[j - 1] + grid[0][j]

        for i in range(1, rows):
            dp[0] = dp[0] + grid[i][0]    # column 0: only from above
            for j in range(1, cols):
                dp[j] = grid[i][j] + min(dp[j], dp[j - 1])

        return dp[cols - 1]


if __name__ == "__main__":
    print(Solution().minPathSum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]))  # 7
    print(Solution().minPathSum([[1, 2, 3], [4, 5, 6]]))             # 12
