# LC 121 parallel version — 2026-12-26 (B, 15min; limit 10min; Quan self-graded A)
#
# Four versions. v1 and v4 are verbatim below.
# v1 first run (import name fixed for him): UnboundLocalError on split
#    (the three defs sit inside maxProfit, after the return).
# v1 -> hand-run fix (Quan found it himself): split used i as the slice start
#    chunks.append(prices[i:i+groups_size]) / chunks.append(prices[i:])
#    -> prices[start:start+groups_size] / prices[start:]
# v3 (verbatim differences from v4): the three defs indented 4 spaces inside
#    class Solution, below maxProfit -> NameError: name 'split' is not defined.
#    ProcessPoolExecutor(max_workers = len(chunks)) already fixed in v3.
# v4: correct once `cocurrent` -> `concurrent` (import spelling not graded).

# ---------------- v1 (verbatim) ----------------
# from process.futures import ProcessPoolExecutor
# class Solution:
#     def maxProfit(self, prices: list[int],workers) -> int:
#         chunks = split(prices, workers)
#         with  ProcessPoolExecutor as executor:
#             result = list(executor.map(summary, chunks))
#         merged = result[0]
#         for right in result[1:]:
#             merged = merge(merged,right)
#         return merged[2]
#
#
#         def summary(prices):
#             lo,hi,best = float('inf'),float('-inf'),float('-inf')
#             for price in prices:
#                 lo = min(lo,price)
#                 hi = max(hi,price)
#                 best = max(best, price-lo)
#             return lo,hi,best
#
#
#         def merge(left,right):
#             left_lo,left_hi,left_best = left
#             right_lo,right_hi,right_best = right
#             lo = min(left_lo, right_lo)
#             hi = max(left_hi, right_hi)
#             best = max(left_best, right_best, right_hi-left_lo)
#             return lo,hi,best
#
#         def split(prices,workers):
#             n = len(prices)
#             if workers > n:
#                 workers = n
#
#             groups_size = n//workers
#
#             start = 0
#             chunks = []
#             for i in range(workers-1):
#                 chunks.append(prices[i:i+groups_size])
#                 start += groups_size
#             chunks.append(prices[i:])
#             return chunks

# ---------------- v4 (verbatim, final) ----------------
from cocurrent.futures import ProcessPoolExecutor
def summary(prices):
    lo,hi,best = float('inf'),float('-inf'),float('-inf')
    for price in prices:
        lo = min(lo,price)
        hi = max(hi,price)
        best = max(best, price-lo)
    return lo,hi,best


def merge(left,right):
    left_lo,left_hi,left_best = left
    right_lo,right_hi,right_best = right
    lo = min(left_lo, right_lo)
    hi = max(left_hi, right_hi)
    best = max(left_best, right_best, right_hi-left_lo)
    return lo,hi,best

def split(prices,workers):
    n = len(prices)
    if workers > n:
        workers = n
    
    groups_size = n//workers

    start = 0
    chunks = []
    for i in range(workers-1):
        chunks.append(prices[start:start+groups_size])
        start += groups_size
    chunks.append(prices[start:])
    return chunks
class Solution:
    def maxProfit(self, prices: list[int],workers) -> int:
        chunks = split(prices, workers)
        with  ProcessPoolExecutor(max_workers = len(chunks)) as executor:
            result = list(executor.map(summary, chunks))
        merged = result[0]
        for right in result[1:]:
            merged = merge(merged,right)
        return merged[2]
