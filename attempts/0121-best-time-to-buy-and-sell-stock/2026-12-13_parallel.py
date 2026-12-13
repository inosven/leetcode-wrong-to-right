# LC 121 Best Time to Buy and Sell Stock（并行版 follow-up）
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
# 日期: 2026-12-13 | 章节: 动态规划 | 结果: B | 用时: 15min（第一档复习；Quan 自评 A）
# 第一版原样保留（含 bug）：函数在 class 里却直接调用；merge 里粘进 summary 的一行；chunking(prices) 少传 workers。

from concurrent.futures import ProcessPoolExecutor

class Solution:

    def summary(prices):
        low = float('inf')
        best = -float('inf')
        high  = -float('inf')
        for price in prices:
            low = min(price, low)
            best = max(best, price - low)
            high = max(price, high)
        return low,high,best

    def merge(left, right):
        left_low,left_high,left_best = left
        right_low,right_high,right_best = right
        low = min(left_low, right_low)
        best = max(best, price - low)
        high = max(left_high, right_high)
        best = max(right_best,left_best, right_high - left_low)
        return low, high, best

    def chunking(prices, workers):
        if len(prices) < workers:
            workers = len(prices)
        chunk_size = len(prices) // workers

        chunks = []
        start = 0
        for _ in range(workers-1):
            chunks.append(prices[start:start+chunk_size])
            start += chunk_size
        chunks.append(prices[start:])
        return chunks

    def max_profit(prices, workers):
        chunks = chunking(prices)
        with ProcessPoolExecutor(max_workers = workers) as excutor:
            summaries = list(excutor.map(summary,chunks))

        merged = summaries[0]

        for s in summaries[1:]:
            merged = merge(merged, s)

        return merged[2]
