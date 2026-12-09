# LC 994 Rotting Oranges
# https://leetcode.com/problems/rotting-oranges/
# 日期: 2026-12-08 | 章节: 图论 | 结果: A | 用时: 10min（三刷）

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        n_fresh = 0
        n_rotten = 0
        rows = len(grid)
        cols = len(grid[0])
        rottens = deque()
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 2:
                    n_rotten +=1
                    rottens.append((i,j))
                elif grid[i][j] == 1:
                    n_fresh += 1
        
        if n_fresh ==0:
            return 0
        
        if n_fresh > 0 and  n_rotten==0:
            return -1



        directions = [(-1,0),(1,0),(0,-1),(0,1)]
        time = 0
        while rottens:
            size = len(rottens)
            for _ in range(size):
                r, c = rottens.popleft()         
                for dc,dr in directions:
                    nr,nc = r+dr, c+dc
                    if 0<=nr<rows and 0<=nc<cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        rottens.append((nr,nc))
                        n_fresh -=1
            time+=1

        return time-1 if n_fresh==0 else -1
