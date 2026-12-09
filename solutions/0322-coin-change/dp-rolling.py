# LC 322 Coin Change
# https://leetcode.com/problems/coin-change/
# 滚动数组：外层 amount、内层 coins，dp[j] 只往回看最多 max(coins) 格 → 只留 max(coins) 个值
# O(n·amount) / O(min(max(coins), amount))

class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        size = min(max(coins), amount + 1)
        last = [float('inf')] * size       # dp[j] 存在 last[j % size]
        last[0] = 0                        # dp[0] = 0

        for j in range(1, amount + 1):
            best = float('inf')
            for coin in coins:
                if j - coin >= 0:
                    best = min(best, last[(j - coin) % size] + 1)
            last[j % size] = best          # 覆盖掉 dp[j - size]，以后用不到了

        ans = last[amount % size]
        return ans if ans != float('inf') else -1
