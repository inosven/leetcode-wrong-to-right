# LC 347 Top K Frequent Elements
# https://leetcode.com/problems/top-k-frequent-elements/
# 桶排序：下标 = 频次，开 n+1 个桶，从高频往低频扫。O(n) / O(n)

from collections import Counter


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        c = Counter(nums)
        n = len(nums)
        buckets = [[] for _ in range(n + 1)]
        for num, count in c.items():
            buckets[count].append(num)

        ans = []
        for count in range(n, 0, -1):
            for num in buckets[count]:
                ans.append(num)
                if len(ans) == k:
                    return ans
        return ans
