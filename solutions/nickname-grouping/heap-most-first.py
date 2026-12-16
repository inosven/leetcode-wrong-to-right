# Nickname Grouping (custom): each group takes the k names with the most
# remaining copies. Popped names wait in `taken` until the group is full,
# so one group never pops the same name twice.
# Invariant: with r groups left, every name has <= r copies left.
# Time O(n log d), space O(d).
import heapq
from typing import List


class Solution:
    def groupNicknames(self, nicknames: List[str], k: int) -> List[List[str]]:
        counts = {}
        for name in nicknames:
            counts[name] = counts.get(name, 0) + 1
        n = len(nicknames)
        if n % k != 0:
            return []
        g = n // k
        for name in counts:
            if counts[name] > g:
                return []

        heap = []
        for name in counts:
            heapq.heappush(heap, (-counts[name], name))

        ans = []
        for _ in range(g):
            group = []
            taken = []
            for _ in range(k):
                item = heapq.heappop(heap)
                neg_count = item[0]
                name = item[1]
                group.append(name)
                if neg_count + 1 < 0:
                    taken.append((neg_count + 1, name))
            for item in taken:
                heapq.heappush(heap, item)
            ans.append(group)
        return ans
