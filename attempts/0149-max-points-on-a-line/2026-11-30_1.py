# LC 149 Max Points on a Line
# https://leetcode.com/problems/max-points-on-a-line/
# 日期: 2026-11-30 | 章节: 哈希表 | 结果: B | 用时: 15min（含口述；hard，Zoox 真题）

# 第一版
class Solution:
    def maxPoints(self, points: list[list[int]]) -> int:
        n = len(points)
        INF = float('inf')
        if n <=2:
            return n
        ans = 2
        for i in range(0,n-1):
            start = points[i]
            lines = defaultdict(list)
            for j in range(i+1,n):
                dx = points[j][0] - start[0]
                dy = points[j][1] - start[1]
                if dx == 0:
                    key = (0,INF)
                else:    
                    gcd = math.gcd(dx,dy)
                    key = (dx/gcd,dy/gcd)
                lines[key].append(points[j])
            for val in lines.values():
                size = len(val)
                ans = max(ans,size)
        return ans+1


# 第二版（ans=1、计数 dict、// 都改了；符号翻转写成了 elif，没算 key）
class Solution2:
    def maxPoints(self, points: list[list[int]]) -> int:
        n = len(points)
        INF = float('inf')
        if n <=2:
            return n
        ans = 1
        for i in range(0,n-1):
            start = points[i]
            lines = {}
            for j in range(i+1,n):
                dx = points[j][0] - start[0]
                dy = points[j][1] - start[1]
                if dx == 0:
                    key = (0,INF)
                elif dx < 0:
                    dx = -dx
                    dy = -dy
                else:    
                    gcd = math.gcd(dx,dy)
                    key = (dx//gcd,dy//gcd)
                lines[key] = lines.get(key,0)+1
            for val in lines.values():
                ans = max(ans,val)
        return ans+1
