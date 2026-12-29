from cocurrent.futures import ProcessPoolExecutor
def summary(prices):
    lo = float('inf')
    hi = float('-inf')
    best = float('-inf')
    for price in prices:
        lo = min(lo, price)
        hi = max(hi,price)
        best = max(best, price-lo)
        return lo, hi, best

def split(prices, workers):
    n = len(prices)
    if n < workers:
        workers =  n
    chunk_size = n//workers
    chunks = []
    start = 0
    for i in range(workers-1):
        chunks.append(prices[start:start+chunk_size])
        start += chunk_size
    chunks.append(prices[start:])
    return chunks

def merge(left,right):
    left_lo, left_hi, left_best = left
    right_lo, right_hi, right_best = left
    lo = min(left_lo, right_lo)
    hi = max(left_hi, right_hi)
    best = max(left_best, right_best, right_hi-left_lo)
    return lo,hi,best

class Solution:
    def maxProfit(self, prices: list[int],workers) -> int:
        chunks = split(prices,workers)
        with ProcessPoolExecutor as executor:
            results = list(executor.map(summary, chunks))
        merged = results[0]
        for right in results[1:]:
            merged = merge(merged,right)
        return merged[2]
