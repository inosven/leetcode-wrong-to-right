# LC 704 Binary Search，左闭右开 [left, right)
# 初始 right = n；循环 left < right；mid 看过后 right = mid（开区间排除 mid）。
# 时间 O(log n)，空间 O(1)
from typing import List


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums)
        while left < right:
            mid = (left + right) // 2
            if nums[mid] < target:
                left = mid + 1
            elif nums[mid] > target:
                right = mid
            else:
                return mid
        return -1
