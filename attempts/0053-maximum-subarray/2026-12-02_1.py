# LC 53 Maximum Subarray
# https://leetcode.com/problems/maximum-subarray/
# 日期: 2026-12-02 | 章节: 动态规划 | 结果: B | 用时: 5min（二刷，Kadane O(1) 写法）

class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # dp[i] 从头到以i为结尾最大和     
        best = 0
        cur = 0

        for num in nums:
            cur = max(cur+num , num)
            best = max(cur, best)
        return best
