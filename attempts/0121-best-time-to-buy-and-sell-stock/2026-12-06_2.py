# LC 121 Best Time to Buy and Sell Stock — 并行版（脱稿重写）
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
# 日期: 2026-12-06 | 章节: 动态规划 | 结果: B | 用时: 20min（并行版第一次计成绩；部件 summarize/merge/split 逐个写，下面是最后提交的拼装版）

from concurrent.futures import ProcessPoolExecutor

class Solution:
    @staticmethod
    def summarize(chunk):
        hi = -float('inf')
        lo = float('inf')
        best = 0

        for i in range(len(chunk)):
            hi = max(hi,chunk[i])
            lo = min(lo,chunk[i])
            best = max(best,chunk[i]-lo)

        return (lo,hi,best)
    
    @staticmethod
    def merge(left,right):
        left_lo,left_hi, left_best = left
        right_lo,right_hi, right_best = right
        lo = min(left_lo,right_lo)
        hi = max(left_hi,right_hi)
        best = max(left_best,right_best,right_hi-left_lo)
        return lo,hi,best

    def split(prices,workers):
        workers = min(len(prices),workers)
        n = len(prices)//workers
        chunks = []
        start = 0
        for i in range(workers-1):
            chunks.append(prices[start:start+n])
            start+=n
        chunks.append(prices[start:])
        return chunks

    def maxProfit(self, prices: list[int], workers) -> int:
        
        chunks = split(prices,workers)
        with ProcessPoolExecutor(max_workers = worers) as executor:
            summaries = list(executor.map(summarize, chunks))
        
        merged = chunks[0]

        for summary in summaries[1:]:
            merged = merge(merged,summary)
        
        return merged[2]

if __name__ == "__main__":
    print(Solution().maxProfit([3, 8, 1, 5, 2, 9, 4], workers=2))
