# LC 260 Single Number III
# https://leetcode.com/problems/single-number-iii/
# 日期: 2026-12-02 | 章节: 位运算 | 结果: B | 用时: 10min（二刷）

class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        xor = 0

        for num in nums:
            xor^=num
        
        for i in range(32):
            if xor>>i & 1 ==1:
                break
        
        ans = [0] * 2

        for num in nums:
            if num >> i & 1 ==1:
                ans[0]^= num
            if num >>i & 1 ==0:
                ans[1]^= num
        return ans
