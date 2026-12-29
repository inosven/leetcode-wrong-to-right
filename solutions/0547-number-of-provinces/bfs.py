from collections import deque


class Solution:
    def findCircleNum(self, isConnected: list[list[int]]) -> int:
        n = len(isConnected)
        seen = [False] * n
        provinces = 0
        for start in range(n):
            if seen[start]:
                continue
            provinces += 1
            seen[start] = True
            q = deque([start])
            while q:
                city = q.popleft()
                for nxt in range(n):
                    if isConnected[city][nxt] == 1 and not seen[nxt]:
                        seen[nxt] = True
                        q.append(nxt)
        return provinces
