class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        # dp[i][j] 用前i个coin正好凑出j的的最小硬币数

        dp = [[float('inf')] for _ in range(amount+1)]
        dp[0] = 0 

        for i in range(1,len(coins)+1):
            for j in range(1,amount+1):
                if j-coins[i-1] >=0:
                    dp[j] = min(dp[j], dp[j-coins[i-1]] + 1)
                else:
                    dp[j] = dp[j]
        return dp[amount] if dp[amount] !=float('inf') else -1
