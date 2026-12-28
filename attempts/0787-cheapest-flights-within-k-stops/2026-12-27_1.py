class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        minD = [float('inf')] * n
        minD[src] = 0
        graph = [[] for _ in range(n)]

        q = deque()

        for s, e, value in flights:
            graph[s].append((e,value))

        stop = k

        q.append((src,0))

        while q and k>=0:
            for _ in range(len(q)):
                start, cost = q.popleft()
                for end, value in graph[start]:
                    if cost + value < minD[end]:
                        minD[end] = cost + value 
                        q.append((end,cost+value))
            
            k -=1
        return minD[dst] if minD[dst]!=float('inf') else -1
