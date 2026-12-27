# LC 931 Minimum Falling Path Sum — 2026-12-26 (A, 15min; limit 15min)
# Verbatim. "自信，免手跑": run as pasted, first run all correct
# (13, 5, 4 on the three given inputs; 5000 random cases incl. negatives and 1 column vs brute force).

class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        rows = len(matrix)
        cols = len(matrix[0])

        for i in range(1,rows):
            for j in range(cols):
                best = matrix[i-1][j]
                if j-1>=0:
                    best = min(matrix[i-1][j-1],best)
                if j<cols-1:
                    best = min(matrix[i-1][j+1],best)
                matrix[i][j] = best + matrix[i][j]
        return min(matrix[rows-1])
