# LC 347 Top K Frequent Elements
# https://leetcode.com/problems/top-k-frequent-elements/
# 大顶堆：存 (-频次, 数)，heapify 后弹 k 次。m = 不同数的个数。O(n + k log m) / O(m)

import heapq
from collections import Counter


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        c = Counter(nums)
        heap = []
        for num, count in c.items():
            heap.append((-count, num))
        heapq.heapify(heap)

        ans = []
        for _ in range(k):
            count, num = heapq.heappop(heap)
            ans.append(num)
        return ans
