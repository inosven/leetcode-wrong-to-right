# LC 1419 Minimum Number of Frogs Croaking
# https://leetcode.com/problems/minimum-number-of-frogs-croaking/
# 前缀计数：任意时刻 c >= r >= o >= a >= k 才合法；正在叫的青蛙数 = c - k，取最大；最后 c == k。O(n) / O(1)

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
