def iceCream(self, truck, sr,sc, grid):
        rows = len(grid)
        cols = len(grid[0])

        if grid[sr][sc] == "#":
            return -1
        minD = [[float('inf') * cols] for _ in range(rows)]
        q = deque()

        q.append((sr,sc))
        minD[sr][sc] = 0
        directions = [(-1,0), (1,0), (0,-1), (0,1)]
        while q:
            r,c = q.popleft()

            for dr,dc in directions:
                nr,nc = r+dr, c+dc
                if 0<=nr<rows and 0<=nc<cols and grid[nr][nc] =="." and minD[nr][nc] ==float('inf'):
                    minD[nr][nc] =  minD[r][c] + 1
                    q.append((nr,nc))
        
        for t, (r,c) in enumerate(truck):
            if minD[r][c] <= t:
                return t
        return -1
