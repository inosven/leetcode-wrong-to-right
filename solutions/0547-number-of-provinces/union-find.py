class UnionFind:
    def __init__(self, n):
        self.count = n
        self.father = [i for i in range(n)]
        self.size = [1] * n

    def find(self, a):
        root = a
        while self.father[root] != root:
            root = self.father[root]
        while self.father[a] != root:  # path compression, iterative
            nxt = self.father[a]
            self.father[a] = root
            a = nxt
        return root

    def union(self, a, b):
        roota = self.find(a)
        rootb = self.find(b)
        if roota == rootb:
            return
        if self.size[roota] < self.size[rootb]:
            roota, rootb = rootb, roota
        self.father[rootb] = roota  # attach root to root, small under big
        self.size[roota] += self.size[rootb]
        self.count -= 1


class Solution:
    def findCircleNum(self, isConnected: list[list[int]]) -> int:
        n = len(isConnected)
        uf = UnionFind(n)
        for i in range(n):
            for j in range(i + 1, n):
                if isConnected[i][j] == 1:
                    uf.union(i, j)
        return uf.count
