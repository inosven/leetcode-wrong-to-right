from collections import deque


class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        graph = [[] for _ in range(numCourses)]  # graph[b]: courses unlocked by b
        indeg = [0] * numCourses  # indeg[a]: prerequisites of a still not taken
        for pair in prerequisites:
            a = pair[0]
            b = pair[1]
            graph[b].append(a)
            indeg[a] += 1

        q = deque()
        for course in range(numCourses):
            if indeg[course] == 0:
                q.append(course)

        taken = 0
        while q:
            course = q.popleft()
            taken += 1
            for nxt in graph[course]:
                indeg[nxt] -= 1
                if indeg[nxt] == 0:  # enqueue exactly when it just became 0
                    q.append(nxt)
        return taken == numCourses
