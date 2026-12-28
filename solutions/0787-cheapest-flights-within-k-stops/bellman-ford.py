# LC 787 Cheapest Flights Within K Stops
# Bellman-Ford 限轮数版：第 r 轮结束后，dist[v] = 最多坐 r 段航班到 v 的最低价。
# 每轮必须从上一轮的副本 prev 读，否则一轮里会连着走好几段，超过 k。
# 时间 O((k+1)·E)，空间 O(n)


class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        dist = [float('inf')] * n
        dist[src] = 0

        for _ in range(k + 1):
            prev = dist.copy()           # 本轮只读 prev
            for flight in flights:
                s = flight[0]
                e = flight[1]
                w = flight[2]
                if prev[s] + w < dist[e]:
                    dist[e] = prev[s] + w

        if dist[dst] == float('inf'):
            return -1
        return dist[dst]
