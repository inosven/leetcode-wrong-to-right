# Nickname Grouping (custom, Zoox onsite) — 2026-12-15, C, 30min
# Quan's versions in order, verbatim. Reviews in notes.md.

# ---- v1 ----
def groupNicknames(self, nicknames: List[str], k: int) -> List[List[str]]:
        counts = {}
        max_count = 0
        for nickname in nicknames:
            counts[nickname] = counts.get(nickname, 0) + 1
            max_count = max(counts[nickname], max_count)
        
        n = len(nicknames)
        if n%k !=0:
            return []
        if max_count > n//k:
            return []

        groups = n // k

        n_counts = len(counts)
        
        ans = [[] * n_counts ] 

        counts = dict(sorted(counts.items(), key=lambda x:x[1]))

        for i in range(groups):
            for j in range(k):
                if j == k:
                    break
                for nickname, count in counts.items():
                    if count!=0:
                        ans[j].append(nickname)
                        counts[nickname]-=1
                    
        return ans

# ---- v2 ----
def groupNicknames(self, nicknames: List[str], k: int) -> List[List[str]]:
        counts = {}
        max_count = 0
        for nickname in nicknames:
            counts[nickname] = counts.get(nickname, 0) + 1
            max_count = max(counts[nickname], max_count)
        
        n = len(nicknames)
        if n%k !=0:
            return []
        if max_count > n//k:
            return []

        groups = n // k

        
        ans = [[] * groups] 

        for i in range(groups):
            taken = 0 
            for nickname, count in counts.items():
                if taken == k:
                    break
                if count!=0:
                    ans[i].append(nickname)
                    counts[nickname]-=1
                    taken +=1
        return ans

# ---- v3 ----
class Solution:
    def groupNicknames(self, nicknames: List[str], k: int) -> List[List[str]]:
        counts = {}
        max_count = 0
        for nickname in nicknames:
            counts[nickname] = counts.get(nickname, 0) + 1
            max_count = max(counts[nickname], max_count)
        
        n = len(nicknames)
        if n%k !=0:
            return []
        if max_count > n//k:
            return []

        nicknames.sort()

        ans_size = n//k

        ans = [[] for _ in range(ans_size)]

        while i < n:
            nickname = nicknames[i]
            while i <= ans_size and i>0 and nicknames[i]==nicknames[i-1]:
                ans[i%ans_size] = nickname
                i+=1
        return ans

# ---- v4 (after seeing the reference answer) ----
def groupNicknames(self, nicknames: List[str], k: int) -> List[List[str]]:
        counts = {}
        max_count = 0
        for nickname in nicknames:
            counts[nickname] = counts.get(nickname, 0) + 1
            max_count = max(counts[nickname], max_count)
        
        n = len(nicknames)
        if n%k !=0:
            return []
        if max_count > n//k:
            return []

        nicknames.sort()

        ans_size = n//k

        ans = [[] for _ in range(ans_size)]

        for i in range(n):
            ans[i%g].append(nicknames[i])
        return ans
