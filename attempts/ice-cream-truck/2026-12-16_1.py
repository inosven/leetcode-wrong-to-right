# Ice Cream Truck (custom, Zoox onsite tier 1) — 2026-12-16, C, 15min
# Quan's unfinished draft, verbatim (does not run). Review in notes.md.

class Solution:
    def catchTruck(self, grid: List[str], sr: int, sc: int, truck: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])

        directions = [(-1,0),(1,0),(0,-1),(0,1),(0,0)]
        dist = []
        n = len(truck)
        for r,c in truck:
            dist.append(abs(x-sr) + abs(y-sc))

        minD = min(dist)
        if minD > n:
            return -1

        visited = set()

        def bfs(sr,sc):
            i=0
            q = deque
            if sr,sc in truck[i]:
                return i
            q.append((sr,sc))
            visited.add((sr,sc))
            while q:
                r,c = q.popleft()
                if [r,c] in truck:
                    return index([r,c)]
            for dr,dc in directions:
                nr,nc = r+dr,c+dc
                if 0<=nr<rows and 0<=nc<cols and not (nr,nc) not in visited:
                    visited.add(nr,nc)
