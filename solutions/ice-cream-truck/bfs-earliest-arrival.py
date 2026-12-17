# Ice Cream Truck (custom): grid with buildings '#', start (sr, sc) at t=0,
# each second move 4-dir or stay; truck[t] = truck cell at second t.
# Return the earliest t when we share a cell with the truck, else -1.
# Staying is allowed -> reachable set only grows -> no t in the state.
# BFS once for earliest arrival d[cell]; meet at t iff d[truck[t]] <= t.
# Time O(mn + T), space O(mn).
from collections import deque
from typing import List


class Solution:
    def catchTruck(self, grid: List[str], sr: int, sc: int, truck: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        INF = float('inf')
        d = [[INF] * cols for _ in range(rows)]

        q = deque()
        q.append((sr, sc))
        d[sr][sc] = 0
        while q:
            r, c = q.popleft()
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == '.' and d[nr][nc] == INF:
                    d[nr][nc] = d[r][c] + 1
                    q.append((nr, nc))

        for t in range(len(truck)):
            r = truck[t][0]
            c = truck[t][1]
            if d[r][c] <= t:        # we arrive first (or same time) and wait
                return t
        return -1
