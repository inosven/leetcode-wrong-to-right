# LC 787 Cheapest Flights Within K Stops
# 按层 BFS：第 r 层 = 坐了 r 段航班。最多坐 k+1 段，所以最多扩展 k+1 层。
# minD[v] = 目前为止、用不超过当前层数的航班到 v 的最低价。
# 剪枝 cost + w < minD[v] 是安全的：先到达的路径段数更少，
# 新路径段数不少、价钱还不更低，就被前者支配。
# 时间 O((k+1)·E)，空间 O(n + E)
from collections import deque


class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        graph = [[] for _ in range(n)]
        for flight in flights:
            s = flight[0]
            e = flight[1]
            w = flight[2]
            graph[s].append((e, w))

        minD = [float('inf')] * n
        minD[src] = 0

        q = deque()
        q.append((src, 0))
        layers_left = k + 1          # 还能坐几段

        while q and layers_left > 0:
            size = len(q)
            for _ in range(size):
                item = q.popleft()
                node = item[0]
                cost = item[1]
                for pair in graph[node]:
                    nxt = pair[0]
                    w = pair[1]
                    if cost + w < minD[nxt]:
                        minD[nxt] = cost + w
                        q.append((nxt, cost + w))
            layers_left -= 1

        if minD[dst] == float('inf'):
            return -1
        return minD[dst]
