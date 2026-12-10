# LC 743 Network Delay Time
# https://leetcode.com/problems/network-delay-time/
# 日期: 2026-12-09 | 章节: 图论 | 结果: B | 用时: 15min（二刷）
# 原样保留（含 bug）：graph[ui].append((wi, ui)) 应 vi；visited[node] = False 应 True

import heapq

class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        graph = [[] for _ in range(n+1)]

        for time in times:
            ui, vi, wi = time
            graph[ui].append((wi, ui))

        INF = float('inf')
        minDist = [INF] * (n+1)
        visited = [False] * (n+1)
        minDist[k] = 0

        heap = []
        heapq.heappush(heap,(0,k))

        while heap:
            val, node = heapq.heappop(heap)
            if visited[node]:
                continue
            visited[node] =False
            for w,u in graph[node]:
                if minDist[node] + w < minDist[u]:
                    minDist[u] = minDist[node] + w
                    heapq.heappush(heap,(minDist[u],u))
        ans = max(minDist[1:])
        return ans if ans != INF else -1
