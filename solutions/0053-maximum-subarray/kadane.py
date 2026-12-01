# LC 53 Maximum Subarray
# https://leetcode.com/problems/maximum-subarray/
# Kadane：dp 只依赖前一项，用 cur 代替；前面的和为负就从 nums[i] 重新开始。O(n) / O(1)

class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        cur = nums[0]
        best = nums[0]
        for i in range(1, len(nums)):
            cur = max(nums[i], cur + nums[i])
            best = max(best, cur)
        return best
