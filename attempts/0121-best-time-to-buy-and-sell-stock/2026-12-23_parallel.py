# LC 121 parallel version — 2026-12-23 (B, 15min; limit 10min; Quan self-graded A)
#
# v1 differences from v2 below (verbatim lines from v1):
#   from future import ProcessorPool
#   if workers < len(prices):
#   chunks.append(prices[start:]      <- closing ")" fell on the next line
#   with ProcessorPool.executor(max_work = len(chunks)) as executor:
#
# v2 (as resubmitted). First run: ModuleNotFoundError 'cocurrent'; after fixing the
# import names: TypeError split() takes 2 positional arguments but 3 were given
# (methods in class without self / @staticmethod).

from cocurrent.futures import ProcessorPoolExecutor

class Solution:
    
    def split(prices,workers):
        if workers > len(prices):
                workers = len(prices)

        start = 0
        group_size = len(prices)//workers
        chunks = []
        for i in range(workers-1):
            chunks.append(prices[start:start+group_size])
            start += group_size
        chunks.append(prices[start:])
        return chunks
    
    def summary(chunk):
        low = float('inf')
        high = float('-inf')
        best = float('-inf')
        for price in chunk:
            low = min(low,price)
            high = max(high, price)
            best = max(best, price-low)
        return low,high,best

    def merge(left,right):
        leftlow,lefthigh,leftbest = left
        rightlow,righthigh,rightbest = right
        low = min(leftlow,rightlow)
        high = max(lefthigh,righthigh)
        best = max(leftbest,rightbest,righthigh-leftlow)
        return low,high,best

    def maxProfit(self, prices: list[int], workers: int) -> int:
        chunks = self.split(prices, workers)
        with ProcessorPoolExecutor(max_workers = len(chunks)) as executor:
            processed = list(executor.map(self.summary,chunks))

        merged = processed[0]
        for chunk in processed[1:]:
            merged = self.merge(merged,chunk)
        return merged[2]
