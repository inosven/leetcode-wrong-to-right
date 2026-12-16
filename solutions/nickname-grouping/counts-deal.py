# Nickname Grouping (custom): split n people into groups of exactly k,
# no repeated nickname inside a group; return any grouping or [] if impossible.
# Deal like cards: same names consecutive, card i goes to group i % groups.
# Time O(n), space O(d) + output (d = distinct nicknames).
from typing import List


class Solution:
    def groupNicknames(self, nicknames: List[str], k: int) -> List[List[str]]:
        counts = {}
        max_count = 0
        for nickname in nicknames:
            counts[nickname] = counts.get(nickname, 0) + 1
            max_count = max(counts[nickname], max_count)

        n = len(nicknames)
        if n % k != 0:
            return []
        groups = n // k
        if max_count > groups:          # pigeonhole: some group gets it twice
            return []

        ans = [[] for _ in range(groups)]
        i = 0                                   # global deal index
        for nickname in counts:
            for _ in range(counts[nickname]):   # same name dealt consecutively
                ans[i % groups].append(nickname)
                i += 1
        return ans
