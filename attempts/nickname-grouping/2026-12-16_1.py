class Solution:
    def groupNicknames(self, nicknames: List[str], k: int) -> List[List[str]]:
        counts = {}

        maxname = 0
        for name in nicknames:
            counts[name] += counts.get(name,0) +1
            maxname = max(maxname, counts[name])
        n = len(nicknames)
        if n%k != 0:
            return []
        if maxname > n//k:
            return []

        n_group = n//k
        names = sorted(nicknames)

        ans = [[] for _ in range(n_group)]
        for i in range(n):
            ans[i%n_group].append(names[i])
        
        return ans
