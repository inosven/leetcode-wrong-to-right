class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        indegrees = [[] for _ in range(numCourses)]

        for i in range(len(prerequisites)):
            indegrees[prerequisites[1]].append(prerequisites[0])
        
        start = deque()
        for i,indegree in enumerate(indegrees):
            if len(indegree) == 0:
                start.append(i)

        while start:
            course = start.popleft()
            for i,indegree in enumerate(indegrees):
                if course in indegree:
                    indegree.remove(course)
            
                if len(indegree) ==0:
                    start.append(i)
        return Ture if all(indegrees) == 0 else -1
