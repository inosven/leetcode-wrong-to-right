# 第一版
def maxPoints(self, points: list[list[int]]) -> int:
        n = len(points)
        globalmax = 1

        for i in range(n-1):
            point = points[i]
            maxpoint = 1
            globalmax = max(globalmax, maxpoint)
            lines_at_point = defaultdict(list)
            for j in range(i+1,n):
                dx = points[j][0] - point[0]
                dy = points[j][1] - point[1]
                if dx == 0:
                    slope = (0,-1)
                if dx<0:
                    dx = -dx
                    dy = -dy
                if dx >0:
                    gcd = math.gcd(dx,dy)
                    slope = (dx//gcd,dy//gcd)
                lines_at_point[slope] = lines_at_point.get(slope,0)+1
                maxpoint = max(maxpoint, lines_at_point[slope])
        return globalmax

# 手跑后自己改的第二版
def maxPoints(self, points: list[list[int]]) -> int:
        n = len(points)
        globalmax = 0

        for i in range(n-1):
            point = points[i]
            maxpoint = 0
            lines_at_point = defaultdict(list)
            for j in range(i+1,n):
                dx = points[j][0] - point[0]
                dy = points[j][1] - point[1]
                if dx == 0:
                    slope = (0,-1)
                if dx<0:
                    dx = -dx
                    dy = -dy
                if dx >0:
                    gcd = math.gcd(dx,dy)
                    slope = (dx//gcd,dy//gcd)
                lines_at_point[slope] = lines_at_point.get(slope,0)+1
                maxpoint = max(maxpoint, lines_at_point[slope])
            globalmax = max(globalmax, maxpoint)

        return globalmax+1
