# LC 994 Rotting Oranges
# https://leetcode.com/problems/rotting-oranges/
# 日期: 2026-11-28 | 章节: 图论 | 结果: B | 用时: 15min（第 1 版）

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        directions = [(-1,0),(1,0),(0,-1),(0,1)]
        rows = len(grid)
        cols = len(grid[0])
        stack = []

        def bfs(y,x):
            time = 0
            while stack:
                r,c = stack.pop()
                for dr,dc in directions:
                    nr,nc = r+dr, c+dc
                    if nr<0 or nr >= rows or nc < 0 or nc >=cols:
                        continue
                    if grid[nr][nc] == 2 or grid[nr][nc] == 0 or grid[nr][nc] == 3:
                        continue
                    if grid[nr][nc] == 1:
                        stack.append((nr,nc))
                        grid[nr][nc] = 3
                time+=1
            return time
        maxtime = 0
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] ==2:
                    stack.append((i,j))
                    time = bfs(i,j)
                    maxtime = max(maxtime,time)
        return maxtime
