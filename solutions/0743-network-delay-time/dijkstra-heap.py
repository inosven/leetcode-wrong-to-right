# LC 743 Network Delay Time — Dijkstra（堆）
# 时间 O(E log E)，空间 O(n + E)
import heapq


class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        graph = [[] for _ in range(n + 1)]
        for u, v, w in times:
            graph[u].append((w, v))

        dist = [float('inf')] * (n + 1)
        dist[k] = 0
        heap = [(0, k)]
        while heap:
            d, cur = heapq.heappop(heap)
            if d > dist[cur]:          # 过期报价
                continue
            for w, nxt in graph[cur]:
                if d + w < dist[nxt]:
                    dist[nxt] = d + w
                    heapq.heappush(heap, (dist[nxt], nxt))

        ans = max(dist[1:])
        if ans == float('inf'):
            return -1
        return ans
