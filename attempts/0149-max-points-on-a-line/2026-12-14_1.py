class Solution:
    def maxPoints(self, points: list[list[int]]) -> int:
        n = len(points)

        best = 0
        for i in range(n-1):
            candidate = points[i]
            lines = {}
            maxline = 0
            for j in range(i+1,n):
                dx = points[j][0]-candidate[0]
                dy = points[j][1]-candidate[1]
                if dx ==0:
                    slope = (0,float('inf'))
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
