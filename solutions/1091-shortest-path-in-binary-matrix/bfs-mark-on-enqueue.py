# LC 1091 Shortest Path in Binary Matrix
# 按层 BFS，8 个方向。入队时就标记 visited（改成 1），每个格子只进队一次。
# 时间 O(n²)，空间 O(n²)；原地改了 grid，面试时说一声。
from collections import deque
from typing import List


class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        n = len(grid)
        if grid[0][0] == 1 or grid[n - 1][n - 1] == 1:
            return -1

        directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
        q = deque()
        q.append((0, 0))
        grid[0][0] = 1                       # 入队即标记
        length = 1                           # 当前层的路径长度（格子数）

        while q:
            size = len(q)
            for _ in range(size):
                cell = q.popleft()
                r = cell[0]
                c = cell[1]
                if r == n - 1 and c == n - 1:
                    return length
                for d in directions:
                    nr = r + d[0]
                    nc = c + d[1]
                    if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == 0:
                        grid[nr][nc] = 1     # 入队即标记
                        q.append((nr, nc))
            length += 1

        return -1
