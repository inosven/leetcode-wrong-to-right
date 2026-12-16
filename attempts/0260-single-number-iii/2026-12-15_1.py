class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        xor = 0

        for num in nums:
            xor^=num
        
        for i in range(32):
            if xor>>i & 1 !=0:
                break

        ans = [0,0]

        for num in nums:
            if num>>i & 1 !=0:
                ans[0]^=num
            else:
                ans[1]^=num
        return ans
