# LC 149 数据放大：Hough 变换找点最多的直线（近似，不能用来提交 LC 149）
# 线写成 ρ = x·cosθ + y·sinθ，每个点给经过它的所有线投票，票最多的格子就是答案
# n 个点、A 个角度格、R 个距离格：时间 O(n·A)，空间 O(A·R)

import math
import random


def hough(points, angles, step):
    """angles = θ 分几格（0° 到 180°）；step = ρ 每格多宽。返回 (theta, rho)。"""
    votes = {}
    best_votes = 0
    best_cell = None

    for a in range(angles):
        theta = math.pi * a / angles
        cos = math.cos(theta)              # 每个角度只算一次
        sin = math.sin(theta)
        for x, y in points:
            rho = x * cos + y * sin
            r = round(rho / step)          # ρ 落在第几格
            cell = (a, r)
            votes[cell] = votes.get(cell, 0) + 1
            if votes[cell] > best_votes:
                best_votes = votes[cell]
                best_cell = cell

    a, r = best_cell
    return math.pi * a / angles, r * step  # 格子编号换回真实的 θ、ρ


def points_on_line(points, theta, rho, dist):
    """到线的距离 <= dist 的点。"""
    result = []
    for x, y in points:
        d = abs(x * math.cos(theta) + y * math.sin(theta) - rho)
        if d <= dist:
            result.append((x, y))
    return result


if __name__ == "__main__":
    random.seed(0)
    points = []
    for _ in range(200):                   # 200 个点在 y = 0.5x + 10 附近，带误差
        x = random.uniform(0, 100)
        points.append((x, 0.5 * x + 10 + random.gauss(0, 0.3)))
    for _ in range(800):                   # 800 个乱点
        points.append((random.uniform(0, 100), random.uniform(0, 100)))

    theta, rho = hough(points, 360, 1.0)   # θ 每格 0.5°，ρ 每格宽 1
    line = points_on_line(points, theta, rho, 1.0)
    k = -math.cos(theta) / math.sin(theta)  # 竖线时 sinθ = 0，不能这样换
    b = rho / math.sin(theta)
    print("theta =", math.degrees(theta), "rho =", rho)
    print("y =", round(k, 3), "x +", round(b, 3))
    print("线上的点:", len(line))
