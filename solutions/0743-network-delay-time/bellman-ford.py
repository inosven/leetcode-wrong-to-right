# LC 743 Network Delay Time — Bellman-Ford（DP：dist 第 i 轮 = 最多 i 条边）
# 时间 O(n · E)，空间 O(n)


class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        dist = [float('inf')] * (n + 1)
        dist[k] = 0
        for _ in range(n - 1):
            changed = False
            for u, v, w in times:
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    changed = True
            if not changed:            # 提前收敛
                break

        ans = max(dist[1:])
        if ans == float('inf'):
            return -1
        return ans
