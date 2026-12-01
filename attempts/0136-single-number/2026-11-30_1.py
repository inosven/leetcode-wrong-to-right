# LC 136 Single Number
# https://leetcode.com/problems/single-number/
# 日期: 2026-11-30 | 章节: 位运算 | 结果: C | 用时: 2min（没学过位运算，先讲了异或性质再写）

class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        ans = 0
        for num in nums:
            ans = ans ^ num
        return ans         
