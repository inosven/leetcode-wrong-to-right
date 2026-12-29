def summary(prices):
    low,high,best = float('inf'),float('-inf'),float('-inf')
    for price in prices:
        low = min(low,price)
        high = max(high,price)
        best = max(best, price - low)
    return low, high, best

def split(prices,worker):
    n = len(prices)
    if n < workers:
        workers = n
    chunk_size = n//workers
    start = 0
    chunks = []
    for i in range(workers-1):
        chunks.append(prices[start:start+chunk_size])
        start += chunk_size
    chunks.append(prices[start:])
    return chunks

def merge(left, right):
    left_low, left_high, left_best = left
    right_low, right_high, right_best = right

    low = min(left_low,right_low)
    high = max(left_high, right_high)
    best = max(left_best, right_best, right_high - left_low)
    return low, high, best

from concurrent.futures import ProcessPoolExecutor
class Solution:
    def maxProfit(self, prices: list[int], workers) -> int:
        chunks = split(prices,workers)
        with ProcessPoolExecutor(max_workers = len(chunks)) as executor:
            results = list(executor.map(summary, chunks))
        merged = resutls[0]
        for right in resutls[1:]:
            merged = merge(merged,right)
        return merged[2]
