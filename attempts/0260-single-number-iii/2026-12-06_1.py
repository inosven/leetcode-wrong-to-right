# LC 260 Single Number III
# https://leetcode.com/problems/single-number-iii/
# 日期: 2026-12-06 | 章节: 位运算 | 结果: A | 用时: 10min（三刷）

class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        ans = [0,0]
        xor = 0
        for num in nums:
            xor ^= num
        
        for i in range(32):
            if xor >> i & 1 != 0:
                break
        
        for num in nums:
            if num>>i & 1 ==0:
                ans[0] ^= num
            else:
                ans[1] ^= num
        
        return ans
