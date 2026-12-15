# 最终版（Dijkstra：heap 存路径最大边，终点成堆顶时停）
class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        directions  = [(-1,0),(1,0),(0,-1),(0,1) ]

        rows = len(heights)
        cols = len(heights[0])

        heap = []
        heapq.heappush(heap,(0,(0,0)))

        visited = [ [False] * (cols) for _ in range(rows)]

        while heap and heap[0][1]!= (rows-1, cols-1):
            cur_eff, (cur_r, cur_c) = heapq.heappop(heap)
            if visited[cur_r][cur_c]:
                continue
            visited[cur_r][cur_c] = True

            for dc, dr in directions:
                nr, nc = cur_r+dr, cur_c+dc
                if 0<=nr<rows and 0<=nc<cols and not visited[nr][nc]:
                    new_eff = max(cur_eff, abs(heights[nr][nc] - heights[cur_r][cur_c]))
                    heapq.heappush(heap,(new_eff,(nr,nc)))
        ans = heap[0][0]
        return ans
