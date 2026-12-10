# LC 1631 Path With Minimum Effort
# https://leetcode.com/problems/path-with-minimum-effort/
# 日期: 2026-12-09 | 章节: 图论 | 结果: B | 用时: 15min（新题，first）
# 第 1 版原样保留（含 bug）：没有 visited → 死循环；effort += eff 累加所有弹出值（应取路径上的最大一步）。

import heapq

class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:

        def geteffort(cur,nxt):
            cur_r,cur_c = cur
            nxt_r,nxt_c = nxt
            return abs(heights[nxt_r][nxt_c] - heights[cur_r][cur_c])

        rows = len(heights)
        cols = len(heights[0])

        directions = [(-1,0),(1,0),(0,1),(0,-1)]
        effort = 0
        heap = []
        heapq.heappush(heap,(0,(0,0)))
        while heap:
            eff, (r,c) = heapq.heappop(heap)
            effort += eff
            if r==rows-1 and c==cols-1:
                return effort

            for dc, dr in directions:
                nr, nc = r + dr , c+dc
                if 0<=nr<rows and 0<=nc<cols:
                    eff = geteffort((r,c),(nr,nc))
                    heapq.heappush(heap, (eff, (nr,nc)))
