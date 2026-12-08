# LC 121 Best Time to Buy and Sell Stock
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
# 日期: 2026-12-07 | 章节: 动态规划 | 结果: A | 用时: 10min（三刷）

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        lo = prices[0]
        maxprofit = 0
        for price in prices[1:]:
            lo = min(lo, price)
            maxprofit = max(maxprofit, price-lo)
        return maxprofit
