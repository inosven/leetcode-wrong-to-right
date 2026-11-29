# LC 1419 Minimum Number of Frogs Croaking
# https://leetcode.com/problems/minimum-number-of-frogs-croaking/
# 日期: 2026-11-29 | 章节: 字符串 | 结果: C | 用时: 15min

class Solution:
    def minNumberOfFrogs(self, croakOfFrogs: str) -> int:
        c =r= o=a= k = 0
        frog =0
        res = 0

        for ch in croakOfFrogs:
            if ch == 'c':
                c += 1
                frog +=1
            elif ch == 'r':
                r +=1
            elif ch == 'o':
                o +=1
            elif ch == 'a':
                a +=1
            elif ch == 'k':
                k +=1
                frog -=1

            res = max(res, frog)
            if c >= r and r >=o and o >= a and a >=k:
                continue
            else:
                return -1
        
        if (c != r or r!=o or o!=a or a!=k):
            return -1
        return res
