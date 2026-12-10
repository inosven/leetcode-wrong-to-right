# LC 1631 Path With Minimum Effort — Prim 式：堆按单步边权，答案 = 终点被接入前弹出过的最大边权
# https://leetcode.com/problems/path-with-minimum-effort/
# 与暴力对拍 3000 组一致。

import heapq

class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        rows = len(heights)
        cols = len(heights[0])
        visited = [[False] * cols for _ in range(rows)]
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        effort = 0
        heap = []
        heapq.heappush(heap, (0, 0, 0))
        while heap:
            step, r, c = heapq.heappop(heap)
            if visited[r][c]:
                continue
            visited[r][c] = True
            effort = max(effort, step)
            if r == rows - 1 and c == cols - 1:
                return effort
            for dr, dc in directions:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < rows and 0 <= nc < cols and not visited[nr][nc]:
                    nxt_step = abs(heights[nr][nc] - heights[r][c])
                    heapq.heappush(heap, (nxt_step, nr, nc))
        return 0
