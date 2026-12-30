# LC 1631 Path With Minimum Effort — 二分答案 + BFS
# 猜上限 t：只走高度差 <= t 的边，能到终点吗？t 越大越容易到（单调）→ 二分找最小的 t
# 时间 O(RC · log H)，H = 最大高度差（<= 10^6，约 20 轮）；空间 O(RC)

from collections import deque


class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        rows = len(heights)
        cols = len(heights[0])
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        def can_reach(t):
            # 只走高度差 <= t 的边，BFS 看能不能从 (0,0) 到 (rows-1, cols-1)
            visited = [[False] * cols for _ in range(rows)]
            queue = deque()
            queue.append((0, 0))
            visited[0][0] = True
            while queue:
                pos = queue.popleft()
                r = pos[0]
                c = pos[1]
                if r == rows - 1 and c == cols - 1:
                    return True
                for d in directions:
                    nr = r + d[0]
                    nc = c + d[1]
                    if 0 <= nr < rows and 0 <= nc < cols and not visited[nr][nc]:
                        if abs(heights[nr][nc] - heights[r][c]) <= t:
                            visited[nr][nc] = True        # 入队时标记
                            queue.append((nr, nc))
            return False

        # 闭区间 [left, right] 里找第一个 can_reach 为 True 的 t
        left = 0
        right = 10 ** 6
        while left < right:
            mid = (left + right) // 2
            if can_reach(mid):
                right = mid          # mid 可行，答案 <= mid
            else:
                left = mid + 1       # mid 不可行，答案 > mid
        return left
