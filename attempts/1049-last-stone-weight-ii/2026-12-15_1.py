# LC 1049 Last Stone Weight II — 2026-12-15, C, 15min
# Submitted version (verbatim):

class Solution:
    def lastStoneWeightII(self, stones: list[int]) -> int:
        n = len(stones)

        target = sum(stones)//2

        dp = [0] * (target+1)

        dp[0] = 0

        for i in range(1,n+1):
            for j in range(target,stones[i-1]-1,-1):
                dp[j] = max(dp[j], dp[j-stones[i-1]] + stones[i-1])

        return sum(stones)-dp[target]-dp[target]

# Earlier version pasted with the question "target 凑不出怎么办" (verbatim):
#
# class Solution:
#     def lastStoneWeightII(self, stones: list[int]) -> int:
#         n = len(stones)
#         target = sum(stones)//2
#         dp = [0] * (target+1) # 在目前背包容量为i时，最多能装多重的石头
#
#         for i in range(n):
#             for j in range(target,stones[i]-1,-1):
#                 dp[j] = max(dp[j],dp[j-stones[i]]+stones[i])
#         return sum(stones)-2*dp[target]
