# LC 260 Single Number III
# https://leetcode.com/problems/single-number-iii/
# 全部异或得 a ^ b（≠ 0）；low = xor & -xor 取 a、b 不同的最低位；按这一位分两组，
# 成对的数进同一组抵消，a、b 分到不同组。O(n) / O(1)

class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        xor = 0
        for num in nums:
            xor ^= num
        low = xor & -xor
        a = 0
        b = 0
        for num in nums:
            if num & low:
                a ^= num
            else:
                b ^= num
        return [a, b]
