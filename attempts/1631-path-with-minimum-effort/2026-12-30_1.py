class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        heap = []

        rows = len(heights)
        cols = len(heights[0])
        visited = [[False] * cols for _ in range(rows)]
        directions = [(-1,0), (1,0), (0,-1), (0,1)]

        heapq.heappush(heap,(0,(0,0))) # effort, pos

        while heap:
            effort, pos = heapq.heappop(heap)
            r,c = pos
            if visited[r][c] == True:
                continue
            visited[r][c] = True
            if pos == (rows-1, cols-1):
                return effort
            for dr, dc in directions:
                nr,nc = r + dr, c + dc
                if 0<=nr<rows and 0<=nc<cols and not visited[nr][nc]:
                    effort = max(effort, heights[nr][nc]-heights[r][c])
                    heapq.heappush(heap,(effort, (nr,nc)))
