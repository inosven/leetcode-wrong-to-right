def name(nicknames,k):
        n = len(nicknames)
        ngroups = n // k 
        c = Counter(nicknames)

        for count in c.values():
            if count > k:
                return []

        ans = [[] for _ in range(ngroups)]
        
        for name,count in c.items():
            start = 0
            for i in range(count):
                ans[(i+start)%ngroups] = name
            
            start+=count
        return ans
