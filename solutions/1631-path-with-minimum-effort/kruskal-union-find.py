# LC 1631 Path With Minimum Effort — 并查集（Kruskal），UnionFind 类写法
# 边按高度差从小到大加入，起点和终点第一次连通时，当前边权就是答案
# 时间 O(RC · log(RC))（排序），空间 O(RC)


class UnionFind:
    def __init__(self, n):
        self.father = list(range(n))
        self.size = [1] * n

    def find(self, x):
        while self.father[x] != x:
            self.father[x] = self.father[self.father[x]]   # 路径压缩
            x = self.father[x]
        return x

    def union(self, a, b):
        root_a = self.find(a)
        root_b = self.find(b)
        if root_a == root_b:
            return False
        if self.size[root_a] < self.size[root_b]:          # 小树挂到大树下
            temp = root_a
            root_a = root_b
            root_b = temp
        self.father[root_b] = root_a
        self.size[root_a] += self.size[root_b]
        return True

    def connected(self, a, b):
        return self.find(a) == self.find(b)


class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        rows = len(heights)
        cols = len(heights[0])
        if rows == 1 and cols == 1:
            return 0

        # 1. 建边：每个格子只连右边和下边，避免重复
        edges = []
        for r in range(rows):
            for c in range(cols):
                node = r * cols + c                      # 二维坐标压成一维编号
                if c + 1 < cols:
                    w = abs(heights[r][c + 1] - heights[r][c])
                    edges.append((w, node, node + 1))
                if r + 1 < rows:
                    w = abs(heights[r + 1][c] - heights[r][c])
                    edges.append((w, node, node + cols))
        edges.sort()

        # 2. 从小到大加边，起点和终点一连通就返回
        uf = UnionFind(rows * cols)
        start = 0
        end = rows * cols - 1
        for edge in edges:
            w = edge[0]
            a = edge[1]
            b = edge[2]
            uf.union(a, b)
            if uf.connected(start, end):
                return w
        return 0
