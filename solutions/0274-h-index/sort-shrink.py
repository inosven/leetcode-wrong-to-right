# LC 274 H-Index: sort ascending; maxh = papers from here on (n - i).
# If this paper has fewer than maxh citations, h can't be maxh -> shrink.
# Time O(n log n), space O(1) extra.
from typing import List


class Solution:
    def hIndex(self, citations: List[int]) -> int:
        maxh = len(citations)
        citations.sort()
        for citation in citations:
            if citation < maxh:
                maxh -= 1
            else:
                return maxh
        return maxh
