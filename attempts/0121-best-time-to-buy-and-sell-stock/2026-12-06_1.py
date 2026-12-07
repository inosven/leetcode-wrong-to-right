# LC 121 Best Time to Buy and Sell Stock
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
# 日期: 2026-12-06 | 章节: 动态规划 | 结果: B | 用时: 5min（二刷）

from concurrent.futures import ProcessPoolExecutor

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)
        dp = [[0] * 2 for _ in range(n)]

        dp[0][0] = -prices[0]
        dp[0][1] = 0

        for i in range(1,n):
            dp[i][0] = max(dp[i-1][0],-prices[0])
            dp[i][1] = max(dp[i-1][1], dp[i-1][0]+prices[0])

        return max(dp[i][1] for i in range(n))
