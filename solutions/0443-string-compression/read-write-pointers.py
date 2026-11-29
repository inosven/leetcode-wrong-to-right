# LC 443 String Compression
# https://leetcode.com/problems/string-compression/
# 读写双指针：read 是当前组起点，内层数完整组；写 ch，count > 1 再逐位写 str(count)。invariant: write <= read。O(n) / O(1)

class Solution:
    def compress(self, chars: list[str]) -> int:
        read = write = 0
        n = len(chars)
        if n  <= 1:
            return n 

        while read < n:
            ch = chars[read]
            count = 0 
            while read < n and chars[read] == ch :
                read +=1
                count+=1
            
            chars[write] = ch
            write+=1
            if count > 1:
                stringn = str(count)
                for i in range(len(stringn)):
                    chars[write] = stringn[i]
                    write+=1
        return write
