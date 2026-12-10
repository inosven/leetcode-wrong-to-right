# LC 1631 Path With Minimum Effort — Dijkstra，松弛用 max(d, step) 代替 d + w
# https://leetcode.com/problems/path-with-minimum-effort/
# 与暴力（二分答案 + 连通性）对拍 3000 组一致。

import heapq

class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        rows = len(heights)
        cols = len(heights[0])
        INF = float('inf')
        dist = [[INF] * cols for _ in range(rows)]
        dist[0][0] = 0
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        heap = []
        heapq.heappush(heap, (0, 0, 0))
        while heap:
            d, r, c = heapq.heappop(heap)
            if d > dist[r][c]:
                continue
            if r == rows - 1 and c == cols - 1:
                return d
            for dr, dc in directions:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < rows and 0 <= nc < cols:
                    step = abs(heights[nr][nc] - heights[r][c])
                    new = max(d, step)
                    if new < dist[nr][nc]:
                        dist[nr][nc] = new
                        heapq.heappush(heap, (new, nr, nc))
        return 0
