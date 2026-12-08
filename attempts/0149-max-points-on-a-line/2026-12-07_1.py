# LC 149 Max Points on a Line
# https://leetcode.com/problems/max-points-on-a-line/
# 日期: 2026-12-07 | 章节: 哈希表 | 结果: B | 用时: 10min（二刷）

class Solution:
    def maxPoints(self, points: list[list[int]]) -> int:
        n = len(points)
        best = 1
        for i in range(n):
            point = points[i]
            x, y = point[0], point[1]
            lines = {}
            max_line = 1
            for j in range(i+1,n):
                dx = points[j][0] - point[0]
                dy = points[j][1] - point[1]

                if dx ==0:
                    slope = (0,float('inf'))
                elif dx<0:
                    dx = -dx
                    dy = -dy
                slope = math.gcd(dx,dy)
                lines[slope] = lines.get(slope, 0) + 1
                max_line = max(max_line, lines[slope])
            best = max(best, max_line)
        return best+1
