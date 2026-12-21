def nickName(names,k):
        c = Counter(names)
        
        n = len(names)
        n_groups = n//k
        for count in c.values():
            if n_groups<count:
                return []
        ans = [[] for _ in range(n_groups)]
        for name, count in c.items():
            for i in range(count):
                ans[i].append(name)
        return ans
