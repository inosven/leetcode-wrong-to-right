# v1（首交）
def icecream(self,grid,sr,sc,truck):
        q = deque()
        if grid[sr][sc] == "#":
            return -1
        q.append((sr,sc))

        directions = [(-1,0),(1,0),(0,-1),(0,1)]
        t = 0
        while q:
            size = len(q)
            for _ in range(size):
                r,c = q.popleft()
                if grid[r][c] =="#":
                    continue
                if [r,c] in truck[t:]:
                    return truck.index([r,c])
                grid[r][c] = '#'
                for dr,dc in directions:
                    nr,nc = r+dr, c+dc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] ==".":
                        q.append((nr,nc))
        return -1


# v2
def icecream(self,grid,sr,sc,truck):
        q = deque()
        if grid[sr][sc] == "#":
            return -1
        q.append((sr,sc))
        rows = len(grid)
        cols = len(grid[0])
        directions = [(-1,0),(1,0),(0,-1),(0,1)]
        # d = [[float('inf')] * cols for _ in range(rows)]    # 改：替代改 grid
        # d[sr][sc] = 0

        t = 0
        ans = float("inf")
        while q:
            size = len(q)
            for _ in range(size):
                r,c = q.popleft()
                if grid[r][c] =="#":
                    continue
                if [r,c] in truck[t:]:
                    ans = min(ans,truck.index([r,c]))
                grid[r][c] = '#'
                for dr,dc in directions:
                    nr,nc = r+dr, c+dc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] ==".":
                        q.append((nr,nc))
            t+=1
        return -1


# v3（d 表）
def icecream(self,grid,sr,sc,truck):
        q = deque()
        if grid[sr][sc] == "#":
            return -1
        q.append((sr,sc))
        rows = len(grid)
        cols = len(grid[0])
        directions = [(-1,0),(1,0),(0,-1),(0,1)]
        d = [[float('inf')] * cols for _ in range(rows)]    # 改：替代改 grid
        d[sr][sc] = 0

        while q:
            r,c = q.popleft()
            for dr,dc in directions:
                nr,nc = r+dr, c+dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] =="." and d[nc][nr] == float('inf'):
                    q.append((nr,nc))
                    d[nr][nc] = d[r][c] +1
        for i in range(len(truck)):
            r = truck[i][0]
            c = truck[i][1]
            if d[r][c] <= i:
                return i
        return -1
