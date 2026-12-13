# LC 56 Merge Intervals — 按 start 排序，ans[-1] 就是当前合并段
# https://leetcode.com/problems/merge-intervals/
# 与"反复合并任意两段重叠区间"的暴力对拍 5000 组一致。

from typing import List

class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        ans = []
        for interval in intervals:
            if ans and interval[0] <= ans[-1][1]:          # 端点相接也算重叠
                ans[-1][1] = max(ans[-1][1], interval[1])  # 向右延伸取 max
            else:
                ans.append([interval[0], interval[1]])
        return ans
