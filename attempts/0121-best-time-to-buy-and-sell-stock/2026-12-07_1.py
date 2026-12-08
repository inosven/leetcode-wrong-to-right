# 2026-12-07 | 动态规划 | A | 10min

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        lo = prices[0]
        maxprofit = 0
        for price in prices[1:]:
            lo = min(lo, price)
            maxprofit = max(maxprofit, price-lo)
        return maxprofit
