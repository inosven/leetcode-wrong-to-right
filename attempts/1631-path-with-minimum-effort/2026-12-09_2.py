# LC 1631 Path With Minimum Effort
# https://leetcode.com/problems/path-with-minimum-effort/
# 日期: 2026-12-09 | 章节: 图论 | 结果: B | 用时: 15min（第 2 版，看了修改后重写）
# 正确（Prim 式）：弹出时没查 visited，仍对（终点前所有弹出 ≤ 答案），只是旧条目重扫邻居；dc, dr 名字反了（方向对称不影响）。

import heapq

class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:

        def geteffort(cur,nxt):
            cur_r,cur_c = cur
            nxt_r,nxt_c = nxt
            return abs(heights[nxt_r][nxt_c] - heights[cur_r][cur_c])

        rows = len(heights)
        cols = len(heights[0])

        visited  = [[False] * cols for _ in range(rows)]

        directions = [(-1,0),(1,0),(0,1),(0,-1)]
        effort = 0
        heap = []
        heapq.heappush(heap,(0,(0,0)))
        while heap:
            eff, (r,c) = heapq.heappop(heap)
            visited[r][c] = True
            effort = max(effort, eff)
            if r==rows-1 and c==cols-1:
                return effort

            for dc, dr in directions:
                nr, nc = r + dr , c+dc
                if 0<=nr<rows and 0<=nc<cols and not visited[nr][nc]:
                    eff = geteffort((r,c),(nr,nc))
                    heapq.heappush(heap, (eff, (nr,nc)))
