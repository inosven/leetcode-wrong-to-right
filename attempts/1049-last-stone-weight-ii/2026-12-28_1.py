class Solution:
    def lastStoneWeightII(self, stones: list[int]) -> int:
        total = sum(stones)
        target = total // 2
        # dp[i][j] 背包容量为j时最多能装
        dp = [float('-inf')] * (target+1)
        dp[0] = 0
        n = len(stones)
        for i in range(1,n+1):
            for j in range(target, stones[i-1]-1,-1):
                dp[j] = max(dp[j], dp[j-stones[i-1]]+stones[i-1])

        return total - dp[target] * 2
