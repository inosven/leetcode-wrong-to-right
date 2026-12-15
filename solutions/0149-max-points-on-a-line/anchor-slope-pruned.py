# 锚点 + 归一化斜率计数，带剪枝
# 竖线单独成 key (0, 1)；dx != 0 时把 dx 翻正，(dx, dy) 除以 gcd 后方向唯一
# 剪枝：以 i 为锚点最多 n - i 个点，不超过 best + 1 就 break（n - i 单调减）
# 时间 O(n^2 log C)，空间 O(n)
from math import gcd

class Solution:
    def maxPoints(self, points: list[list[int]]) -> int:
        n = len(points)

        best = 0
        for i in range(n-1):
            if best + 1 >= n - i:
                break
            candidate = points[i]
            lines = {}
            maxline = 0
            for j in range(i+1,n):
                dx = points[j][0]-candidate[0]
                dy = points[j][1]-candidate[1]
                if dx == 0:
                    slope = (0, 1)
                else:
                    div = gcd(dx,dy)
                    if dx<0:
                        dx = -dx
                        dy = -dy
                    slope = (dx//div, dy//div)
                lines[slope] = lines.get(slope,0) + 1
                maxline = max(maxline, lines[slope])
            best = max(maxline, best)

        return best+1
