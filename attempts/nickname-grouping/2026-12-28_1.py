def name(self,nicknames,k):
        c = Counter(nicknames)
        n = len(nicknames)
        n_groups = n//k
        for max_c in c.values():
            if max_c > n_groups:
                return []
        start = 0
        ans = [[] for _ in range(n_groups)]
        for name, count in c.items():
            for i in range(count):
                ans[(i+start)%n_groups] = name
            start += count
        return ans
