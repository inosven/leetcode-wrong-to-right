# LC 56 Merge Intervals
# https://leetcode.com/problems/merge-intervals/
# 日期: 2026-12-13 | 章节: 贪心 | 结果: B | 用时: 15min（mock，计 Zoox 题单不计 A 率；Quan 以前做过，repo 无记录）
# 原样保留（含 bug）：max(left_most, ...) 应 right_most；靠 interval == intervals[-1] 收尾（单区间返回 []，重复值多收尾）

from typing import List

class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x:x[0])
        right_most = intervals[0][1]
        left_most = intervals[0][0]
        ans = []
        for interval in intervals[1:]:
            if interval[0] > right_most:
                ans.append([left_most,right_most])
                right_most = interval[1]
                left_most = interval[0]
            else:
                right_most = max(left_most, interval[1])
            if interval == intervals[-1]:
                    ans.append([left_most,right_most])
        return ans
