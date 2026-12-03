# LC 137 Single Number II
# https://leetcode.com/problems/single-number-ii/
# 日期: 2026-12-02 | 章节: 位运算 | 结果: B | 用时: 5min（三刷）

class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        ans = 0
        for i in range(32):
            total_at_i = 0
            for num in nums:
               total_at_i += num >> i & 1
            if total_at_i %3 !=0:
               ans |= 1<<i & 1

        if ans >= (1 >>31):
            ans-= (1 <<32)

        return ans
