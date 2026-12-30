def summary(prices):
    low,high,best = float('inf'), float('-inf'), float('-inf')
    for price in prices:
        low = min(low, price)
        high = max(high, price)
        best = max(best, price-low)
    return low, high, best

def split(prices, workers):
    if len(prices) < workers:
        workers = len(prices) 
    chunk_size = len(prices) // workers
    chunks = []
    start = 0
    for i in range(workers-1):
        chunks.append(prices[start:start + chunk_size])
        start += chunk_size
    chunks.append(prices[start:])
    return chunks

def merge(left, right):
    leftlow, lefthigh, leftbest = left
    rightlow, righthigh, rightbest = right
    low = min(leftlow, rightlow)
    high = max(lefthigh, righthigh)
    best = max(leftbest, rightbest, righthigh-leftlow)
    return low, high, best

from concurrent.futures import ProcessPoolExecutor:
class Solution:
    def maxProfit(self, prices: list[int], workers) -> int:
        chunks = split(prices, workers)
        with ProcessPoolExecutor(max_workers=len(chunks)) as executor:
            results = list(executor.map(summary, chunks))
        merged = results[0]
        for right in results[1:]:
            merged = merge(merged, right)
        return merged[2]
