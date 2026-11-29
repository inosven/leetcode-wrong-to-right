# LC 443 String Compression
# https://leetcode.com/problems/string-compression/
# 日期: 2026-11-29 | 章节: 双指针 | 结果: B | 用时: 15min（第 2 版）

class Solution:
    def compress(self, chars: list[str]) -> int:
        read = write = 0
        n = len(chars)
        if n  <= 1:
            return n 

        while read < n:
            ch = chars[read]
            count = 0 
            while read < n and chars[read] == chars[write] :
                read +=1
                count+=1
            
            chars[write] = ch
            write+=1
            stringn = str(count)
            for i in range(len(stringn)):
                chars[write] = stringn[i]
                write+=1
        return write
