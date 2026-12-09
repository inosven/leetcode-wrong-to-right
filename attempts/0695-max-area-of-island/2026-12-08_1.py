# LC 695 Max Area of Island
# https://leetcode.com/problems/max-area-of-island/
# 日期: 2026-12-08 | 章节: 图论 | 结果: A | 用时: 10min

class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        best = 0 
        stack = []
        rows = len(grid)
        cols = len(grid[0])


        directions = [(-1,0),(0,-1),(1,0),(0,1)]
        def dfs(i,j):
            stack.append((i,j))
            area =1
            grid[i][j] = 0
            while stack:
                r, c = stack.pop()
                for dr, dc in directions:
                    nr, nc = r + dr, c+dc

                    if 0<=nr<rows and 0<= nc <cols and grid[nr][nc] == 1:
                        area+=1
                        stack.append((nr,nc))
                        grid[nr][nc] = 0

            return area

        
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    area = dfs(i,j)
                    best = max(best,area)
        
        return best
