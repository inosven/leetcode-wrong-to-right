# LC 53 Maximum Subarray
# https://leetcode.com/problems/maximum-subarray/
# 日期: 2026-11-30 | 章节: 动态规划 | 结果: B | 用时: 5min（口述时 dp 定义为"0..i 中的最大子数组和"，被指出后改成"以 i 结尾"）

class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # dp[i] 从0-i 中间的以i结尾的最大subrray 值
        n = len(nums)
        dp = [-float('inf')] * n
        dp[0] = nums[0]

        for i in range(1,n):
            dp[i] = max(nums[i], dp[i-1]+nums[i])
        return max(dp)
