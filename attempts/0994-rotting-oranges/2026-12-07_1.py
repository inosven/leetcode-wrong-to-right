# LC 994 Rotting Oranges
# https://leetcode.com/problems/rotting-oranges/
# 日期: 2026-12-07 | 章节: 图论 | 结果: B | 用时: 15min（二刷）

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        n_fresh = 0

        rottens = deque()
        rows = len(grid)
        cols = len(grid[0])

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] ==1:
                    n_fresh+=1
                elif grid[i][j] ==2:
                    rottens.append((i,j))
        
        if n_fresh==0:
            return 0
        if n_fresh!=0 and len(rottens) ==0:
            return -1

        directions = [(-1,0),(1,0),(0,-1),(0,1)]
        time = 0
        while rottens:
            size = len(rottens)
            for _ in range(size):
                x,y = rottens.popleft()
                for dx,dy in directions:
                    nx,ny = x+dx,y+dy
                    if 0<=nx<cols and 0<=ny<rows:
                        rottens.append((nx,ny))
                        n_fresh-=1
            time+=1
        
        return time-1 if n_fresh==0 else -1
