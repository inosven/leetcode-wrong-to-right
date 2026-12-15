# 第 1 版（Prim 堆 + push 时更新全局 max，错）
class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        rows = len(heights)
        cols = len(heights[0])

        visited = [[False] * (cols) for _ in range(rows)]

        directions = [(-1,0), (1,0), (0,-1), (0,1)]
        heap = []
        heapq.heappush(heap,(0,(0,0)))
        max_effort = 0
        while heap:
            effort, (r,c) = heapq.heappop(heap)
            print(r,c)
            if (r,c) == (rows-1, cols-1):
                return max_effort
            if visited[r][c]:
                continue
            visited[r][c] = True
            for dc, dr in directions:
                nr, nc = r+dr, c+dc
                if 0<=nr<rows and 0<=nc<cols and not visited[nr][nc]:
                    new_effort = heights[nr][nc] - heights[r][c]
                    if new_effort > max_effort:
                        max_effort = new_effort
                    heapq.heappush(heap,(new_effort,(nr,nc)))
