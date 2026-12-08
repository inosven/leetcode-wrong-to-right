# LC 347 Top K Frequent Elements
# https://leetcode.com/problems/top-k-frequent-elements/
# 日期: 2026-12-07 | 章节: 栈与队列 | 结果: B | 用时: 15min（二刷）

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        c = Counter(nums)
        heap = []
        cton = defaultdict(list)
        for num, count in c.items():
            cton[count].append(num)
        
        cton = dict(sorted(cton.items(), key=lambda item:item[0], reverse=True))
        
        i = k
        ans = []
        while i>0:
            for count, num in cton.items():
                for n in num:
                    ans.append(n)
                    i-=1
                    if i ==0:
                        break
        return ans
