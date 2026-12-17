# v1 (submitted first)
class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        rows = len(heights)
        cols = len(heights[0])
        directions = [(-1,0),(1,0),(0,-1),(0,1)]
        heap = []
        heapq.heappush(heap,(0,(0,0)))
        maxeff = 0
        visited = [[False] * (cols) for _ in range(rows)]
        while heap:
            eff, (r,c) = heapq.heappop(heap)
            if visited[r][c]:
                continue
            visited[r][c] = True
            if (r,c) == (rows-1, cols-1):
                return eff

            for dr, dc in directions:
                nr,nc = dr+r, dc+c
                if 0 <= nr < rows and 0 <= nc < cols and not visited[nr][nc]:
                    new_effort = abs(heights[r][c] - heights[nr][nc])
                    maxeff = max(new_effort,maxeff)
                    heapq.heappush(heap,(new_effort,(nr,nc)))

# v2 (after hand-run found the bug)
class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        rows = len(heights)
        cols = len(heights[0])
        directions = [(-1,0),(1,0),(0,-1),(0,1)]
        heap = []
        heapq.heappush(heap,(0,(0,0)))
        maxeff = 0
        visited = [[False] * (cols) for _ in range(rows)]
        while heap:
            eff, (r,c) = heapq.heappop(heap)
            maxeff = max(eff,maxeff)

            if visited[r][c]:
                continue
            visited[r][c] = True
            if (r,c) == (rows-1, cols-1):
                return maxeff

            for dr, dc in directions:
                nr,nc = dr+r, dc+c
                if 0 <= nr < rows and 0 <= nc < cols and not visited[nr][nc]:
                    new_effort = abs(heights[r][c] - heights[nr][nc])
                    heapq.heappush(heap,(new_effort,(nr,nc)))
