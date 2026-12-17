class Solution:
    def lastStoneWeightII(self, stones: list[int]) -> int:
        target = sum(stones) // 2

        # dp[i][j] 用前0-i个石头在容量为J的背包里，最多装多少？

        dp = [0] * (target+1)

        for i in range(len(stones)):
            for j in range(target, stones[i-1]-1,-1):
                dp[j] = max(dp[j],dp[j-stones[i-1]] + stones[i-1])
        
        ans = sum(stones) - dp[target] * 2
        return ans
