# LC 931 Minimum Falling Path Sum — 2026-12-23 attempt 1 (B, 15min)
# v1 was identical except the second branch was `if j == cols-1 :` (if / if / else):
# at j == 0 the else also ran -> cell added twice, and matrix[i-1][-1] silently read the last column.
# v2 (below): `elif`. Correct for LC's n x n input.
class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        rows = len(matrix)
        cols = len(matrix[0])
        for i in range(1,rows):
            for j in range(cols):
                if j == 0:
                    matrix[i][j] = min(matrix[i-1][j], matrix[i-1][j+1]) + matrix[i][j]
                elif j == cols-1 :
                    matrix[i][j] = min(matrix[i-1][j], matrix[i-1][j-1]) + matrix[i][j]
                else:
                    matrix[i][j] = min(matrix[i-1][j], matrix[i-1][j-1], matrix[i-1][j+1]) + matrix[i][j]
        return min(matrix[rows-1])
