# LC 1631 Path With Minimum Effort
# https://leetcode.com/problems/path-with-minimum-effort/
# 日期: 2026-12-13 | 章节: 图论 | 结果: B | 用时: 15min（二刷）
# 原样保留（含 bug）：heap[0][2] 应 [1]；columns 应 cols；nc 用了 cur_r；循环里覆盖 cur_eff；return heap[0] 应 [0][0]

import heapq

class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        directions  = [(-1,0),(1,0),(0,-1),(0,1) ]

        rows = len(heights)
        cols = len(heights[0])

        heap = []
        heapq.heappush(heap,(0,(0,0)))

        visited = [ [False] * (cols) for _ in range(rows)]

        while heap and heap[0][2]!= (rows-1, columns-1):
            cur_eff, (cur_r, cur_c) = heapq.heappop(heap)
            if visited[cur_r][cur_c]:
                continue
            visited[cur_r][cur_c] = True

            for dc, dr in directions:
                nr, nc = cur_r+dr, cur_r+dc
                if 0<=nr<rows and 0<=nc<cols and not visited[nr][nc]:
                    cur_eff = max(cur_eff, abs(heights[nr][nc] - heights[cur_r][cur_c]))
                    heapq.heappush(heap,(cur_eff,(nr,nc)))
        ans = heap[0]
        return ans
