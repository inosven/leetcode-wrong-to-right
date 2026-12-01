# LC 149 Max Points on a Line
# https://leetcode.com/problems/max-points-on-a-line/
# 锚点 + 约分斜率：固定 i，对每个 j 算 (dx, dy)，用 gcd 约分并统一 dx > 0（竖线单独一个 key），
# 同一锚点下 key 相同 ⇔ 同一条线。答案 = 最大计数 + 1（锚点自己）。O(n² log C) / O(n)

import math


class Solution:
    def maxPoints(self, points: list[list[int]]) -> int:
        n = len(points)
        if n <= 2:
            return n
        ans = 1
        for i in range(n - 1):
            if ans + 1 >= n - i:
                break
            lines = {}
            for j in range(i + 1, n):
                dx = points[j][0] - points[i][0]
                dy = points[j][1] - points[i][1]
                if dx == 0:
                    key = (0, 1)
                else:
                    if dx < 0:
                        dx = -dx
                        dy = -dy
                    g = math.gcd(dx, dy)
                    key = (dx // g, dy // g)
                lines[key] = lines.get(key, 0) + 1
                ans = max(ans, lines[key])
        return ans + 1
