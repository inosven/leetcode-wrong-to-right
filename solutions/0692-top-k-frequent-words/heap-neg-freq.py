# LC 692 Top K Frequent Words — heapify (-freq, word), pop k
# Time O(n + k log m), Space O(m); m = number of distinct words
import heapq
from typing import List


class Solution:
    def topKFrequent(self, words: List[str], k: int) -> List[str]:
        freq = {}
        for word in words:
            freq[word] = freq.get(word, 0) + 1

        heap = []
        for word, count in freq.items():
            heap.append((-count, word))   # higher count first; ties: smaller word first
        heapq.heapify(heap)

        ans = []
        for _ in range(k):
            item = heapq.heappop(heap)
            ans.append(item[1])
        return ans


if __name__ == "__main__":
    print(Solution().topKFrequent(["i", "love", "leetcode", "i", "love", "coding"], 2))  # ['i', 'love']
    print(Solution().topKFrequent(["the", "day", "is", "sunny", "the", "the", "the", "sunny", "is", "is"], 4))
