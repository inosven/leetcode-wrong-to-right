# LC 1419 Minimum Number of Frogs Croaking
# https://leetcode.com/problems/minimum-number-of-frogs-croaking/
# 日期: 2026-12-01 | 章节: 字符串 | 结果: A | 用时: 10min（二刷，前缀计数）

class Solution:
    def minNumberOfFrogs(self, croakOfFrogs: str) -> int:
        c = r=o=a=k=0

        frog = 0
        max_frog = 0
        for i in range(len(croakOfFrogs)):
            if croakOfFrogs[i] == 'c':
                frog+=1
                c+=1
                max_frog = max(max_frog,frog)
            elif croakOfFrogs[i] == 'k':
                frog -=1
                k+=1
            elif croakOfFrogs[i] == 'r':
                r +=1
            elif croakOfFrogs[i] == 'o':
                o +=1
            elif croakOfFrogs[i] == 'a':
                a +=1
            
            if not c>=r>=o>=a>=k:
                return -1
        return max_frog if (c==r==o==a==k) else -1
