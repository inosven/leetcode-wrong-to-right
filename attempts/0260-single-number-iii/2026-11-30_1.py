# LC 260 Single Number III
# https://leetcode.com/problems/single-number-iii/
# 日期: 2026-11-30 | 章节: 位运算 | 结果: C | 用时: 15min（位运算第三课）

# 第一版
class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        xor = 0
        if len(nums) ==2:
            return nums

        for num in nums:
            xor^=num
        
        for i in range(32):
            if xor >>i &1 ==1:
                return i
        ans=[0] *2
        for num in nums:
            if num >> i & 1 ==1:
                ans[0] ^= num
            elif num >> i & 0 ==0:
                ans[1] ^= num
        
        return ans


# 第二版（return → break；& 0 → & 1 == 0）
class Solution2:
    def singleNumber(self, nums: list[int]) -> list[int]:
        xor = 0
        if len(nums) ==2:
            return nums

        for num in nums:
            xor^=num
        
        for i in range(32):
            if xor >>i & 1 ==1:
                break
        ans=[0] *2
        for num in nums:
            if num >> i & 1 ==1:
                ans[0] ^= num
            elif num >> i & 1 ==0:
                ans[1] ^= num
        
        return ans
