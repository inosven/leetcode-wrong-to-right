class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid)
        
        directions = [(-1,0),(1,0),(0,-1),(0,1)]
        def bfs(i,j):
            q = deque()
            q.append((i,j))
            grid[i][j]=0
            area = 0
            while q:
                r,c = q.popleft()
                area+=1
                for dr,dc in directions:
                    nr,nc = r+dr, c+dc
                    if 0<=nr<rows and 0<=nc<cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 0
                        q.append((nr,nc))
            return area
        
        max_area = 0
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] ==1:
                    area = bfs(i,j)
                    max_area = max(max_area,area)
        return max_area
