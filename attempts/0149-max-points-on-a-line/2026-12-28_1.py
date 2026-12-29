class Solution:
    def maxPoints(self, points: list[list[int]]) -> int:
        n = len(points)
        max_global = 0
        for i in range(n-1):
            lines = {}
            max_count = 0
            for j in range(i+1,n):
                dx = points[j][0] - points[i][0]
                dy = points[j][1] - points[i][1]
                if dx ==0:
                    slope = (0,float('inf'))
                else:
                    if dx<0:
                        dx,dy = -dx, -dy

                    gcd = math.gcd(dx,dy)
                    slope = (dx//gcd,dy//gcd)
                lines[slope] = lines.get(slope,0) + 1
                max_count = max(lines[slope], max_count)
            max_global = max(max_global, max_count)
        return max_global + 1
