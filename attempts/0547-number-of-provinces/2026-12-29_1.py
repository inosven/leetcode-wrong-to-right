class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n = len(isConnected)
        uf = UnionFind(n)
        for i in range(n):
            for j in range(i+1,n):
                if isConnected[i][j] ==1:
                    uf.union(i,j)
        return uf.count

class UnionFind:
    def __init__(self,n):
        self.count = n
        self.father = [i for i in range(n)]
        self.size = [1] * n
    def find(self,a):
        if self.father[a] == a:
            return a
        else:
            self.father[a] = self.find(self.father[a])
            return self.father[a]
    
    def union(self,a,b):
        if self.size[a] > self.size[b]:
            a,b = b,a
        roota = self.find(a)
        rootb = self.find(b)

        if roota != rootb:
            self.father[b] = roota
            self.size[b] += self.size[a]
            self.size[a] = self.size[b]
            self.count-=1
        return

    def isSame(self,a,b):
        a = self.find(a)
        b = self.find(b)
        return a == b
