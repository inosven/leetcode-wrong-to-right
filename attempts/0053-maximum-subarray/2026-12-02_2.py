# LC 53 Maximum Subarray
# https://leetcode.com/problems/maximum-subarray/
# 日期: 2026-12-02 | 章节: 动态规划 | 结果: A | 用时: 10min（三刷，dp 数组版）

class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # dp[i] 以i为结尾的最大subarray 值
        n = len(nums)
        dp = [0] * (n)

        dp[0] = nums[0]

        for i in range(1,n):
            dp[i] = max(dp[i-1]+nums[i], nums[i])
        return max(dp)
