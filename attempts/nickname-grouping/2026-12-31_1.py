def name(self, nicknames: list[str]):
        n = len(nicknames)
        c = Counter(nicknames)
        n_groups = n//k

        for count in c.values():
            if count > n_groups:
                return []
        start = 0
        
        ans = [[] for _ in range(n)]

        for name, count in c.items():
            for i in range(count):
                ans[(i+start)%n_groups].append(name)
                start +=count
        return ans
