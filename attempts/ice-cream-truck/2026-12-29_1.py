def icecream(self,grid,truck,sr,sc):
        q = deque()
        if grid[sr][sc] == "#":
            return -1
        q.append((sr,sc))

        rows = len(grid)
        cols = len(grid[0])

        midD = [[float('inf') * cols] for _ in range(rows)]

        midD[sr][sc] = 0
        directions = [(-1,0), (1,0), (0,-1), (0,1)]

        while q:
            r,c = q.popleft()
            for dr,dc in directions:
                nr,nc = r+dr, c+dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == '.' and midD[nr][nc] == float('inf'):
                    q.append((nr,nc))
                    midD[nr][nc] = midD[r][c] + 1
        
        for t in truck:
            time = midD[t[0]][t[1]]
            if time <= t:
                return t
        return -1
