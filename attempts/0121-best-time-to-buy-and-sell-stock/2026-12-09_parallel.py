# LC 121 Best Time to Buy and Sell Stock（并行版 follow-up）
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
# 日期: 2026-12-09 | 章节: 动态规划 | 结果: B | 用时: 15min（并行版脱稿重写，LC 上写、无法运行）
# 原样保留（含 bug）：prices/price 混用、wokers 拼写、main 无参数、map 未包 list、返回整个元组、无 __main__ guard

def summary(prices):
        lo = float('inf')
        hi = float('-inf')
        best = float('-inf')
        for price in prices:
            lo = min(prices, lo)
            hi = max(hi, prices)
            best = max(best, price-lo)
        return lo,hi,best


def split(prices,workers):
        if len(prices) < workers:
            workers = len(prices)
        batch_size = len(prices)//workers
        start = 0
        price_lst = []
        for i in range(workers-1):
            price_lst.append(prices[start:start+batch_size])
            start+=batch_size
        price_lst.append(prices[start:])
        return price_lst
def merge(left,right):
        left_lo,left_hi,left_best = left
        right_lo,right_hi,right_best = right
        lo = min(left_lo, right_lo)
        hi = max(left_hi,right_hi)
        best = max(left_best, right_best, right_hi-left_lo)
        return lo,hi,best

def main():
        price_lst = split(prices,wokers=2)
        with ProcessPoolExecutor(max_workers = wokers) as executor:
            results = executor.map(summary,price_lst)

        merged = results[0]
        for result in results[1:]:
            merged = merge(merged, result)

        return merged
