class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        graph = [[] for _ in range(numCourses)]
        
        indegrees = [] * numCourses

        for ai, bi in prerequisites:
            graph[bi].append(ai)
            indegrees[bi] +=1

        q = deque()
        for i in range(indegrees):
            if indegrees[i] == 0:
                q.append(i)

        if len(q) == 0:
            return False

        while q:
            course = q.popleft()
            for nxt in graph[course]:
                indegrees[nxt] -= 1
                if indegrees[nxt] ==0:
                    q.append(nxt)
        for indegree in indegrees:
            if indegree!=0:
                return False
        return True
