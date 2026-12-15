class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # dp[i][j] consider first i coins， to make it j
        m = len(coins)

        dp = [ [float('inf')] * (amount+1) for _ in range(m+1)]

        for i in range(m+1):
            dp[i][0] = 0

        for i in range(1,m+1):
            for j in range(1,amount+1):
                if j>=coins[i-1]:
                    dp[i][j] = min(dp[i][j-coins[i-1]] +1, dp[i-1][j])
                else:
                    dp[i][j] = dp[i-1][j]

        return dp[m][amount] if dp[m][amount]!=float('inf') else -1
