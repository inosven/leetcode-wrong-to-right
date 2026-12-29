def nickname(self,nicknames):
        c = Counter(nicknames)
        n = len(nicknames)

        most_count = n//k
        for count in c.values:
            if count > most_count:
                return []
        ans = [] * k

        start = 0
        for name, count in c.items:
            for i in range(count):
                ans[(start + i) % k].append(name)
            start +=count
        return ans
