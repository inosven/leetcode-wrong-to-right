class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        heap = []
        minDist = [float('inf')] * (n+1)

        graph = [[] for _ in range(n+1)]

        for ui, vi, wi in times:
            graph[ui].append((wi,vi))
        
        heapq.heappush(heap,(0,k))
        minDist[k] = 0

        while heap:
            dist, node = heapq.heappop(heap)
            for wi, vi in graph[node]:
                if minDist[node] + wi < minDist[vi]:
                    minDist[vi] = minDist[node] + wi
                    heapq.heappush(heap, (minDist[vi], vi))
        
        return max(minDist[1:]) if all(minDist[i+1]!=float('inf') for i in range(len(minDist)-1)) else -1
