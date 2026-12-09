# LC 743 Network Delay Time — SPFA（队列版 Bellman-Ford）
# 最坏 O(n · E)；可处理负权边。不能用 visited：dist 变小就要重新入队。
from collections import deque


class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        graph = [[] for _ in range(n + 1)]
        for u, v, w in times:
            graph[u].append((w, v))

        dist = [float('inf')] * (n + 1)
        dist[k] = 0
        in_queue = [False] * (n + 1)   # 只防队列里重复，出队就清掉
        q = deque([k])
        in_queue[k] = True
        while q:
            cur = q.popleft()
            in_queue[cur] = False
            for w, nxt in graph[cur]:
                if dist[cur] + w < dist[nxt]:
                    dist[nxt] = dist[cur] + w
                    if not in_queue[nxt]:
                        q.append(nxt)
                        in_queue[nxt] = True

        ans = max(dist[1:])
        if ans == float('inf'):
            return -1
        return ans
