def icecream(self,grid,truck,sr,sc):

        if grid[sr][sc] == "#":
            return -1

        rows = len(grid)
        cols = len(grid)

        q = deque()
        minT = [[float('inf')] * cols for _ in range(rows)]
        directions = [(-1,0), (1,0), (0,-1), (0,1)]
        minT[sr][sc] = 0
        q.append((sr,sc))

        while q:
            r,c = q.popleft()

            if grid[r][c] == "#":
                continue

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "." and minT == [float('inf')]:
                    minT[nr][nc] = minT[r][c] + 1
                    q.append((nr,nc))
        
        for t, (r,c) in truck.items():
            if minT[r][c] <= t:
                return t
        return -1
