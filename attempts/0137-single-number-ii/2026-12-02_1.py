# LC 137 Single Number II
# https://leetcode.com/problems/single-number-ii/
# 日期: 2026-12-02 | 章节: 位运算 | 结果: C | 用时: 15min（二刷；第一版先 sum 再拆位，定义错）

# 第一版
class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        ans = 0

        total = sum(nums)

        for i in range(32):
            total_at_i = total >>i & i 
            if total_at_i %3 !=0:
                ans |= (1<<i)

        if ans >= (1<<31):
            ans -= (1<<32)
        return ans


# 第二版（逐个数取第 i 位再相加）
class Solution2:
    def singleNumber(self, nums: list[int]) -> int:
        ans = 0

        for i in range(32):
            total_at_i = 0
            for num in nums:
                total_at_i += num>>i & 1
            if total_at_i % 3 !=0:
                ans |= 1<<i
        
        if ans >= 1<<31:
            ans -= 1<<32
        return ans
