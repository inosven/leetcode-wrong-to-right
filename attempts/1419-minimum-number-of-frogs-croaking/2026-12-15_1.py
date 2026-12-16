class Solution:
    def minNumberOfFrogs(self, croakOfFrogs: str) -> int:
        c = 0
        r = 0
        o = 0
        a = 0
        k = 0

        frog = 0
        max_frog = 0
        for s in croakOfFrogs:
            if s == 'c':
                c+=1
                frog +=1
                max_frog = max(max_frog,frog)
            elif s == 'r':
                r +=1
            elif s == 'o':
                o +=1
            elif s == 'a':
                a +=1
            elif s == 'k':
                k +=1
                frog -=1
            if c>=r and r>=o and o>=a and a>=k:
                continue
            else:
                return -1
        return max_frog if frog==0 else -1
