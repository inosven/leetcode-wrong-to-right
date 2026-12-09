# LC 994 数据放大：网格按行切成 k 块，每块当成一台机器（单进程模拟）
# 每分钟：先交换边界上刚烂的列号，再各自扩散一层，最后汇总
# 总计算 O(mn)；k 台机器每台约 O(mn/k)，每个边界格子最多只发一次，总通信 O(k · cols)


class Block:
    """一台机器，只有自己这几行。"""

    def __init__(self, grid):
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0])
        self.fresh = 0
        self.frontier = []                 # 上一分钟刚烂的，就是单机版队列里的那一层
        for r in range(self.rows):
            for c in range(self.cols):
                if grid[r][c] == 1:
                    self.fresh += 1
                elif grid[r][c] == 2:
                    self.frontier.append((r, c))

    def top(self):
        """发给上面邻居：我第一行刚烂的列号。"""
        result = []
        for r, c in self.frontier:
            if r == 0:
                result.append(c)
        return result

    def bottom(self):
        """发给下面邻居：我最后一行刚烂的列号。"""
        result = []
        for r, c in self.frontier:
            if r == self.rows - 1:
                result.append(c)
        return result

    def rot(self, r, c, new):
        if 0 <= r < self.rows and 0 <= c < self.cols and self.grid[r][c] == 1:
            self.grid[r][c] = 2
            self.fresh -= 1
            new.append((r, c))

    def step(self, from_up, from_down):
        """过一分钟，返回烂了几个。"""
        new = []
        for r, c in self.frontier:         # 自己块内扩散
            self.rot(r - 1, c, new)
            self.rot(r + 1, c, new)
            self.rot(r, c - 1, new)
            self.rot(r, c + 1, new)
        for c in from_up:                  # 上面邻居传染我的第一行
            self.rot(0, c, new)
        for c in from_down:                # 下面邻居传染我的最后一行
            self.rot(self.rows - 1, c, new)
        self.frontier = new
        return len(new)


def oranges_rotting(grid, k):
    rows = len(grid)
    k = min(k, rows)
    blocks = []
    for i in range(k):
        part = grid[i * rows // k:(i + 1) * rows // k]
        blocks.append(Block([row[:] for row in part]))

    time = 0
    while sum(b.fresh for b in blocks) > 0:
        # 1. 交换边界：所有机器先发完
        tops = [b.top() for b in blocks]
        bottoms = [b.bottom() for b in blocks]

        # 2. 各自扩散一层（真实环境里同时跑）
        changed = 0
        for i in range(k):
            from_up = bottoms[i - 1] if i > 0 else []
            from_down = tops[i + 1] if i < k - 1 else []
            changed += blocks[i].step(from_up, from_down)

        # 3. 汇总
        if changed == 0:                   # 还有新鲜的，但没有一个变烂
            return -1
        time += 1
    return time


if __name__ == "__main__":
    print(oranges_rotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]], 2))   # 4
