# LC 1631 Path With Minimum Effort — 并查集（Kruskal）
# 边按高度差从小到大加入，起点和终点第一次连通时，当前边权就是答案
# 时间 O(RC · log(RC))（排序），空间 O(RC)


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

        # 2. 并查集
        father = list(range(rows * cols))

        def find(x):
            while father[x] != x:
                father[x] = father[father[x]]            # 路径压缩
                x = father[x]
            return x

        def union(a, b):
            root_a = find(a)
            root_b = find(b)
            if root_a != root_b:
                father[root_a] = root_b

        # 3. 从小到大加边，起点终点一连通就返回
        start = 0
        end = rows * cols - 1
        for edge in edges:
            w = edge[0]
            a = edge[1]
            b = edge[2]
            union(a, b)
            if find(start) == find(end):
                return w
        return 0
