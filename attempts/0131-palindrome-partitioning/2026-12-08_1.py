# LC 131 Palindrome Partitioning
# https://leetcode.com/problems/palindrome-partitioning/
# 日期: 2026-12-08 | 章节: 回溯 | 结果: B | 用时: 10min（三刷）

class Solution:
    def partition(self, s: str) -> list[list[str]]:
        n = len(s)
        def ispa(s):
            left = 0
            right = n-1
            while left<=right:
                if s[left] == s[right]:
                    left+=1
                    right-=1
                else:
                    return False
            return True
        
        path =[]
        ans = []
        def bt(start):
            if start >= n:
                ans.append(path[:])
            
            for i in range(start,n):
                cur = s[start:i+1]
                if ispa(cur):
                    path.append(cur)
                    bt(i+1)
                    path.pop()
        bt(0)
        return ans
