# 二维 0-1 背包：dp[i][j] = 前 i 块石头、容量 j 时能装到的最大重量
class Solution:
    def lastStoneWeightII(self, stones: list[int]) -> int:
        total = sum(stones)
        target = total // 2
        n = len(stones)
        dp = [[0] * (target + 1) for _ in range(n + 1)]
        for i in range(1, n + 1):
            s = stones[i - 1]
            for j in range(1, target + 1):
                if j >= s:
                    dp[i][j] = max(dp[i - 1][j], dp[i - 1][j - s] + s)
                else:
                    dp[i][j] = dp[i - 1][j]
        return total - 2 * dp[n][target]
