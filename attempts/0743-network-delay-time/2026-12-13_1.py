# LC 743 Network Delay Time
# https://leetcode.com/problems/network-delay-time/
# 日期: 2026-12-13 | 章节: 图论 | 结果: B | 用时: 15min（三刷）
# 原样保留（含 bug）：graph = [] * (n+1)；minDist 初始化 0 应 INF；while heapq 应 heap；不可达没返回 -1

import heapq

class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        INF = float('inf')
        graph = [] * (n+1)
        minDist = [0] * (n+1)

        for ui, vi, wi in times:
            graph[ui].append((wi,vi))


        minDist[k] = 0

        heap = []

        heapq.heappush(heap, (0,k))

        while heapq:
            weight, node = heapq.heappop(heap)
            for wi,vi in graph[node]:
                if minDist[node] + wi < minDist[vi]:
                    minDist[vi] = minDist[node] + wi
                    heapq.heappush(heap, (minDist[vi],vi))
        return max(minDist[1:])
