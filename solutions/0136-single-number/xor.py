# LC 136 Single Number
# https://leetcode.com/problems/single-number/
# 异或：a ^ a = 0，a ^ 0 = a，满足交换结合 → 出现两次的两两抵消，只剩出现一次的。O(n) / O(1)

class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        ans = 0
        for num in nums:
            ans = ans ^ num
        return ans
