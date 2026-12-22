# Quan 的逐层 BFS 写法，最小修改后可运行（O(mn·T)，大数据会超时；正解见 bfs-earliest-arrival.py）
from collections import deque


def catch(grid, sr, sc, truck):
    rows = len(grid)
    cols = len(grid[0])
    seen = [[False] * cols for _ in range(rows)]
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    q = deque()
    q.append((sr, sc))
    t = 0
    ans = float('inf')
    while q:
        size = len(q)
        for _ in range(size):
            r, c = q.popleft()
            if seen[r][c]:
                continue
            seen[r][c] = True
            # 第 t 秒最早到 (r, c)；之后车第一次来这格的时刻就是在这格能追上的最早时刻
            if [r, c] in truck[t:]:
                ans = min(ans, truck.index([r, c], t))
            for dr, dc in directions:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == '.' and not seen[nr][nc]:
                    q.append((nr, nc))
        t += 1
    if ans == float('inf'):
        return -1
    return ans


if __name__ == "__main__":
    g = ["...", ".#.", "..."]
    assert catch(g, 0, 0, [[2, 2], [2, 2], [2, 1], [2, 0], [1, 0]]) == 3
    assert catch(g, 0, 0, [[0, 2], [1, 2], [2, 2]]) == -1
    assert catch(g, 0, 0, [[0, 0]]) == 0
    assert catch([".."], 0, 0, [[0, 1], [0, 1], [0, 0]]) == 1
    print("ok")
