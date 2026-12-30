# v1: union-find template alone
class UnionFind:

    def __init__(self, n):
        self.parent = [i+i for i in range(n)]
    
    def find(self,x):
        if self.parent[x] == x:
            return x
        self.parent[x] = self.find(parent[x])
        return self.parent[x]

    def union(self,x,y):
        rootx = self.find(x)
        rooty = self.find(y)
        if rootx == rooty:
            return
        self.parent[x] = rooty
        return

    def isSame(self,x,y):
        rootx = self.find(x)
        rooty = self.find(y)
        return rootx == rooty

# v2: LC 684
class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        n = 0
        for a,b in edges:
            n = max(n,a,b)
        uf = UnionFind(n)
        
        for a,b in edges:
            if not uf.isSame(a,b):
                uf.union(a,b)
            else:
                return [a,b]



class UnionFind:

    def __init__(self, n):
        self.parent = [i for i in range(n+1)]
    
    def find(self,x):
        if self.parent[x] == x:
            return x
        self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self,x,y):
        rootx = self.find(x)
        rooty = self.find(y)
        if rootx == rooty:
            return
        self.parent[rootx] = rooty
        return

    def isSame(self,x,y):
        rootx = self.find(x)
        rooty = self.find(y)
        return rootx == rooty
