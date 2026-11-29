# LC 994 Rotting Oranges
# https://leetcode.com/problems/rotting-oranges/
# 日期: 2026-11-28 | 章节: 图论 | 结果: B | 用时: 15min（第 2 版）

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        directions = [(-1,0),(1,0),(0,-1),(0,1)]
        rows = len(grid)
        cols = len(grid[0])
        q = deque()
        fresh = 0
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 2:
                    q.append((i,j))
                if grid[i][j] == 1:
                    fresh+=1
        if fresh==0:
            return 0
        time = 0
        while q:
            size = len(q)
            while size > 0:
                r,c = q.pop()
                for dr,dc in directions:
                    nr,nc = r+dr, c+dc
                    if nr<0 or nr >= rows or nc < 0 or nc >=cols:
                        continue
                    if grid[nr][nc] == 2 or grid[nr][nc] == 0:
                        continue
                    if grid[nr][nc] == 1:
                        q.append((nr,nc))
                        grid[nr][nc] = 2
                        fresh-=1
                size-=1
            time+=1
        return time if fresh==0 else -1
