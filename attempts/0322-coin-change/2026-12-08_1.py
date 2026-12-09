# LC 322 Coin Change
# https://leetcode.com/problems/coin-change/
# 日期: 2026-12-08 | 章节: 动态规划 | 结果: B | 用时: 10min（二刷，两版）

class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        #dp[i][j] 用前i个coin 凑出j的最小硬币数
        n = len(coins)

        dp = [[0]* (amount+1) for _ in range(n+1)]

        dp[0][0] = 0

        for i in range(n+1):
            dp[i][0] = 0
        
        for j in range(1,amount+1):
            dp[0][j] = float('inf')

        
        for i in range(1,n+1):
            for j in range(1,amount+1):
                if j-coins[i-1] >=0:
                    dp[i][j] = min(dp[i-1][j], dp[i][j-coins[i-1]])
                else:
                    dp[i][j] = dp[i-1][j]
        

        return dp[n][amount]


# 第 2 版：一维
class Solution2:
    def coinChange(self, coins: list[int], amount: int) -> int:
        #dp[i][j] 用前i个coin 凑出j的最小硬币数
        n = len(coins)

        dp = [float('inf')]* (amount+1)

        dp[0]= 0
                
        for i in range(1,n+1):
            for j in range(amount,coins[i-1]-1,-1):
                    dp[j] = min(dp[j], dp[j-coins[i-1]]+1)
        

        return dp[amount] if dp[amount]!=float('inf') else -1
