# LC 994 Rotting Oranges
# https://leetcode.com/problems/rotting-oranges/
# 多源 BFS：所有烂橘子同时入队（第 0 分钟），按层处理（append + popleft），只在 fresh > 0 时推进分钟；最后 fresh > 0 → -1。O(mn) / O(mn)

from collections import deque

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
        while q and fresh > 0:
            size = len(q)
            while size > 0:
                r,c = q.popleft()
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
