class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        directions = [(-1,0),(1,0),(0,1),(0,-1),(-1,-1),(1,-1),(-1,1),(1,1)]
        q = deque()
        rows = len(grid)
        cols = len(grid[0])
        if grid[0][0] == 1:
            return -1
        q.append((0,0))
        ans = 1
        while q:
            size  = len(q)
            for _ in range(size):
                r, c = q.popleft()
                if (r,c) == (rows - 1, cols - 1):
                    return ans
                if grid[r][c] == 1:
                    continue
                grid[r][c] = 1
                for dr, dc in directions:
                    nr,nc = r+dr, c+dc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 0:
                        q.append((nr,nc))
            ans+=1

        return -1
