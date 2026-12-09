# LC 695 数据放大：网格按行切成 k 块，每块当成一台机器（单进程模拟）
# 每台算自己块内的岛，只交回第一行、最后一行的岛名和每座岛的面积；主机用并查集合并跨边界的岛
# 每台约 O(mn/k)；主机 O(k·cols + 岛的总数)（并查集近似 O(1)）


def summarize(part, block_id):
    """一台机器：返回 (第一行的岛名, 最后一行的岛名, {岛名: 面积})。"""
    rows = len(part)
    cols = len(part[0])
    name = [[None] * cols for _ in range(rows)]   # 每格属于哪座岛，水是 None
    areas = {}

    def dfs(i, j, island):
        stack = [(i, j)]
        name[i][j] = island
        area = 0
        while stack:
            r, c = stack.pop()
            area += 1
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < rows and 0 <= nc < cols and part[nr][nc] == 1 and name[nr][nc] is None:
                    name[nr][nc] = island
                    stack.append((nr, nc))
        return area

    for i in range(rows):
        for j in range(cols):
            if part[i][j] == 1 and name[i][j] is None:
                island = (block_id, len(areas))   # 名字带机器编号，各台不会重名
                areas[island] = dfs(i, j, island)

    return name[0], name[rows - 1], areas


def max_area(grid, k):
    rows = len(grid)
    k = min(k, rows)

    # 1. 每台机器算自己的块（真实环境里同时跑）
    results = []
    for b in range(k):
        part = grid[b * rows // k:(b + 1) * rows // k]
        results.append(summarize(part, b))

    # 2. 并查集：一开始每座岛自己一组
    parent = {}
    size = {}
    for top, bottom, areas in results:
        for island in areas:
            parent[island] = island
            size[island] = areas[island]

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]         # 路径压缩
            x = parent[x]
        return x

    def union(x, y):
        x = find(x)
        y = find(y)
        if x == y:                                # 已经是同一座，面积不能再加
            return
        if size[x] < size[y]:
            x, y = y, x
        parent[y] = x                             # 小的并到大的
        size[x] += size[y]

    # 3. 合并边界：上块最后一行 和 下块第一行，同一列都是陆地就合并
    cols = len(grid[0])
    for b in range(k - 1):
        upper = results[b][1]
        lower = results[b + 1][0]
        for c in range(cols):
            if upper[c] is not None and lower[c] is not None:
                union(upper[c], lower[c])

    best = 0
    for island in size:
        best = max(best, size[island])
    return best


if __name__ == "__main__":
    print(max_area([[1, 1, 1], [1, 0, 1], [1, 0, 1], [1, 1, 1]], 2))   # 10
