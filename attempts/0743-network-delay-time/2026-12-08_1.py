# LC 743 Network Delay Time
# https://leetcode.com/problems/network-delay-time/
# 日期: 2026-12-08 | 章节: 图论 | 结果: C | 用时: 20min

# 版本 1：Dijkstra（堆）
class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        graph = [[] for _ in range((n+1))]
        for start, end , value in times:
            graph[start].append((value,end)) 
        heap = []
        heapq.heappush(heap,(0,k))
        visited = [False] * (n+1)
        minDist = [float('inf')] * (n+1)
        minDist[k]=0
        while heap:
            val, cur = heapq.heappop(heap)
            if visited[cur]:
                continue
            visited[cur] = True
            for value,nxt in graph[cur]:
                if not visited[nxt] and minDist[cur]+value < minDist[nxt]:
                    minDist[nxt] = minDist[cur]+value
                    heapq.heappush(heap,(minDist[nxt],nxt))
        
        return max(minDist[1:]) if all(visited[1:]) else -1


# 版本 2：队列（SPFA）
class Solution2:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        minDist = [float('inf')] * (n+1)
        minDist[k] = 0

        graph = [ [] for _ in range(n+1)]
        for u, v, w in times:
            graph[u].append((w,v))
        
        q = deque()
        q.append(k)
        while q:            
            node = q.popleft()
            nxts = graph[node]
            for w,v in nxts:
                if minDist[node] + w < minDist[v]:
                    q.append(v)
                    minDist[v] = minDist[node] + w
        
        ans = max(minDist[1:])

        return ans if ans!=float('inf') else -1
