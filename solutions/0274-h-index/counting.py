# LC 274 H-Index: h <= n, so bucket counts 0..n (cap at n), scan h from n down.
# Time O(n), space O(n).
from typing import List


class Solution:
    def hIndex(self, citations: List[int]) -> int:
        n = len(citations)
        cnt = [0] * (n + 1)
        for c in citations:
            if c >= n:
                cnt[n] += 1
            else:
                cnt[c] += 1
        at_least = 0
        for h in range(n, -1, -1):
            at_least += cnt[h]          # papers with >= h citations
            if at_least >= h:
                return h
        return 0
