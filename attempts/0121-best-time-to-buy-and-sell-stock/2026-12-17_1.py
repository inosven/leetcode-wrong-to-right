class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        INF = float('inf')
        low = INF
        best = -INF
        for price in prices:
            low = min(price, low)
            best = max(best, price-low)
        return best
