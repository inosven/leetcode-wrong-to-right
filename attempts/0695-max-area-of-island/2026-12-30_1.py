class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])


        def bfs(r,c):
            area = 0
            q = deque()
            if grid[r][c] == 1:
                q.append((r,c))
            
            direcitons  = [(-1,0), (1,0), (0,-1), (0,1)]

            while q:
                row, col = q.popleft()
                if grid[row][col] == 0:
                    continue
                grid[row][col] = 0
                area+=1
                for dr,dc in direcitons:
                    nr, nc = dr + row, dc + col
                    if 0<=nr<rows and 0<=nc<cols and grid[nr][nc] == 1:
                        q.append((nr,nc))
            
            return area
        maxA = 0
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    area = bfs(i,j)
                    maxA = max(maxA, area)
        return maxA
