# LC 692 Top K Frequent Words
# https://leetcode.com/problems/top-k-frequent-words/
# 日期: 2026-12-06 | 章节: Heap | 结果: B | 用时: 10min（repo 首次记录；12-01 在别处用分桶法做过一次）

class Solution:
    def topKFrequent(self, words: List[str], k: int) -> List[str]:
        freq = {}
        for word in words:
            freq[word] = freq.get(word,0) + 1

        fnw = []
        for w,f in freq.items():
            fnw.append((-f,w))
        heapq.heapify(fnw)
        ans = []
        for _ in range(k):
            f,w = heapq.heappop(fnw)
            ans.append(w)
        return ans
