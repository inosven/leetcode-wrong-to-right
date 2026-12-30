# v1 按层 BFS（计分）
class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        graph = [[] for _ in range(n)]
        minD = [float('inf')] * n

        for flight in flights:
            fromi, toi, pricei = flight
            graph[fromi].append((pricei,toi))

        q = deque()

        q.append((0,src)) # total_price, city    
        minD[src] = 0
        stops = k

        while q and k>=0:
            for _ in range(len(q)):
                cost, start = q.popleft()
                for value,end in graph[start]:
                    if cost + value < minD[end]:
                        minD[end] = cost + value
                        q.append((cost + value, end))
            k-=1
        return minD[dst] if minD[dst]!=float('inf') else -1


# v2 Bellman-Ford（练习）
class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        minD = [float('inf')] * n
        minD[src] = 0

        for _ in range(k+1):
            prev = minD.copy()
            for fromi, toi, pricei in flights:
                if prev[fromi] == float('inf'):
                    continue
                if prev[fromi] + pricei < minD[toi]:
                    minD[toi] = prev[fromi] + pricei
        return minD[dst] if minD[dst] != float('inf') else -1
