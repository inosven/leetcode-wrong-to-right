# Ice Cream Truck — 2026-12-23 attempt 1 (B, 25min; limit 20min)

# ---------- v1 (grid is list[str]: grid[r][c] = '#' raises TypeError; enqueue checks grid[r][c];
#                returns truck.index on the first hit) ----------
# def catch(grid: list[str], sr: int, sc: int, truck: list[list[int]]) -> int:
#
#         rows = len(grid)
#         cols = len(grid[0])
#         direcitons = [(-1,0), (1,0), (0,-1), (0,1)]
#         q =deque()
#         q.append((sr,sc))
#         t = 0
#         while q:
#             size = len(q)
#             for _ in range(size):
#                 r,c = q.popleft()
#                 if grid[r][c] == '#':
#                     continue
#                 grid[r][c] = '#'
#                 if [r,c] in truck[t:]:
#                     return truck.index([r,c])
#                 for dr, dc in direcitons:
#                     nr,nc = dr+r,dc+c
#                     if 0 <= nr < rows and 0 <= nc < cols and grid[r][c] == '.':
#                         q.append((nr,nc))
#
#             t+=1
#         return -1

# ---------- v2: visited table, grid[nr][nc]; still `return min(ans,truck.index([r,c]))` / `return -1`
# ---------- v3: `return min(ans,t+truck[t:].index([r,c]))`, `return ans if ans!=float('inf') else -1`
# ---------- v4 (final, correct): `ans = min(...)` ----------
def catch(grid: list[str], sr: int, sc: int, truck: list[list[int]]) -> int:
        
        rows = len(grid)
        cols = len(grid[0])
        direcitons = [(-1,0), (1,0), (0,-1), (0,1)]
        q =deque()
        q.append((sr,sc))
        t = 0
        ans = float('inf')
        visited = [[False] * cols for _ in range(rows)]
        while q:
            size = len(q)
            for _ in range(size):
                r,c = q.popleft()
                if visited[r][c]:
                    continue
                visited[r][c] = True
                if [r,c] in truck[t:]:
                    ans =  min(ans,t+truck[t:].index([r,c]))
                for dr, dc in direcitons:
                    nr,nc = dr+r,dc+c
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == '.' and not visited[nr][nc]:
                        q.append((nr,nc))
            
            t+=1
        return ans if ans!=float('inf') else -1
