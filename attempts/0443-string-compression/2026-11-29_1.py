# LC 443 String Compression
# https://leetcode.com/problems/string-compression/
# 日期: 2026-11-29 | 章节: 双指针 | 结果: B | 用时: 15min（第 1 版）

class Solution:
    def compress(self, chars: list[str]) -> int:
        left = right = 0
        n = len(chars)
        if n  <= 1:
            return n 
        for i in range(len(chars)):
            larger10 = False
            while right<n-1 and chars[left] == chars[right]:
                count = 0
                right+=1
                if right >=n:
                    break
                count +=1
                if count >=10:
                    larger10 = True

            chars[left] = chars[right-1]
            left+=1
            if left>=n:
                    break

            if larger10:
                first = count//10
                res = count - first*10
                chars[left] = first
                left+=1
                if left>=n:
                    break
                chars[left] = res
                left+=1
                if left>=n:
                    break
                count = 1
            else:
                chars[left] = count
                left+=1
                if left>=n:
                    break
        return left-1
