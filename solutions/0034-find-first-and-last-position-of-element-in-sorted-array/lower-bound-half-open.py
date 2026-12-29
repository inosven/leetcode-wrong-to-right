# LC 34 Find First and Last Position of Element in Sorted Array
# lower_bound(x) = 第一个 >= x 的下标，左闭右开 [lo, hi)。
# invariant：lo 左边都 < x，hi 及右边都 >= x；结束时 lo == hi 即分界线。
# 第一次出现 = lower_bound(target)；最后一次 = lower_bound(target + 1) - 1。
# 时间 O(log n)，空间 O(1)
from typing import List


class Solution:
    def lower_bound(self, nums: List[int], x: int) -> int:
        lo = 0
        hi = len(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] < x:
                lo = mid + 1
            else:
                hi = mid
        return lo

    def searchRange(self, nums: List[int], target: int) -> List[int]:
        left = self.lower_bound(nums, target)
        if left == len(nums) or nums[left] != target:
            return [-1, -1]
        right = self.lower_bound(nums, target + 1) - 1
        return [left, right]
