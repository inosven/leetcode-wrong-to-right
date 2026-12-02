# LC 136 Single Number
# https://leetcode.com/problems/single-number/
# 日期: 2026-12-01 | 章节: 位运算 | 结果: A | 用时: 5min（二刷）

class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        ans = 0
        for num in nums:
            ans^=num
        return ans
