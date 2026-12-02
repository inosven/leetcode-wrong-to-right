# LC 443 String Compression
# https://leetcode.com/problems/string-compression/
# 日期: 2026-12-01 | 章节: 双指针 | 结果: A | 用时: 15min（二刷，读写双指针）

class Solution:
    def compress(self, chars: list[str]) -> int:
        read = write =0
        n = len(chars)

        while read < n:
            cur = chars[read]
            count = 0
            while read<n and cur ==chars[read]:
                read+=1
                count+=1
            chars[write] = cur
            write+=1
            if count != 1:
               strcount = str(count)
               for i in range(len(strcount)):
                chars[write] = strcount[i]
                write+=1
        return write
