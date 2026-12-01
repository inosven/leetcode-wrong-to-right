# LC 137 Single Number II
# https://leetcode.com/problems/single-number-ii/
# 日期: 2026-11-30 | 章节: 位运算 | 结果: C | 用时: 15min（逐位计数 mod 3；|= 和补码转换不懂，讲解）

class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        ans = 0

        for i in range(32):
            total_sum_for_bit_i = 0
            for num in nums:
                total_sum_for_bit_i += (num>>i) & 1
            if total_sum_for_bit_i % 3 != 0:
                ans |= (1<<i)
        
        if ans >= (1<<31):
            ans -= (1<<32)
        return ans
