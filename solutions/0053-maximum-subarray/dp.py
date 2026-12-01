# LC 53 Maximum Subarray
# https://leetcode.com/problems/maximum-subarray/
# DP：dp[i] = 以 i 结尾的最大子数组和 = max(nums[i], dp[i-1] + nums[i])；答案 max(dp)。O(n) / O(n)

class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [0] * n
        dp[0] = nums[0]
        for i in range(1, n):
            dp[i] = max(nums[i], dp[i - 1] + nums[i])
        return max(dp)
