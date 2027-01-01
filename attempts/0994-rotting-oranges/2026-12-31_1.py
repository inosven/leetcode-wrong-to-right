class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        q = deque()
        freshes = 0
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    freshes +=1
                elif grid[i][j] == 2:
                    q.append((i,j))
                    
        if freshes==0:
            return 0

        if len(q)==0:
            return -1
        directions = [(-1,0),(1,0),(0,-1),(0,1)]
        time = 0
        while q:
            size = len(q)
            for _ in range(size):
                r,c = q.popleft()
                print(freshes)
                for dr,dc in directions:
                    nr, nc = r + dr,c + dc
                    if 0<=nr<rows and 0<=nc<cols and grid[nr][nc] ==1:
                        grid[nr][nc] = 2
                        freshes -=1
                        q.append((nr,nc))
            time +=1
        
        return time-1 if freshes ==0 else -1
