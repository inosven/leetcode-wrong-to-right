class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        ans = 0
        for i in range(32):
            total_at_i = 0
            for num in nums:
                total_at_i += num>>i & 1
            
            if total_at_i%3 ==1:
                ans |= (1<<i)

            if ans >= 1<<31:
                ans -= 1<<32 
        return ans
