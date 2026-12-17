class Solution:
    def hIndex(self, citations: list[int]) -> int:
        maxh = len(citations)
        citations.sort()
        for citation in citations:
            if citation<maxh:
                maxh-=1
        return maxh
