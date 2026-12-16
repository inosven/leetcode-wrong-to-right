class Solution:
    def partition(self, s: str) -> list[list[str]]:
        n = len(s)
        path = []
        ans = []
        def isPa(s):
            left = 0
            right = len(s)-1
            while left <= right:
                if s[left]!=s[right]:
                    return False
                left +=1
                right -=1
            return True    

        def bt(start):
            if start == n:
                ans.append(path[:])
            
            for i in range(start,n):
                candidate = s[start:i+1]
                if isPa(candidate):
                    path.append(candidate)
                    bt(i+1)
                    path.pop()

        bt(0)
        return ans
