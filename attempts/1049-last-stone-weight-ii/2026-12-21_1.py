class Solution:
    def lastStoneWeightII(self, stones: list[int]) -> int:
        target = sum(stones)//2
        n =len(stones)
        dp = [[0] * (target+1) for _ in range(n+1)]

        for i in range(n+1):
            dp[i][0] = 0

        for i in range(1,n+1):
            for j in range(1,target+1):
                if j >=stones[i-1]:
                    dp[i][j] = max(dp[i-1][j-stones[i-1]]+stones[i-1], dp[i-1][j])
                else:
                    dp[i][j] = dp[i-1][j]
        return sum(stones)- 2* dp[n][target]

# review 后改写的一维版
class Solution:
    def lastStoneWeightII(self, stones: list[int]) -> int:
        target = sum(stones)//2
        n =len(stones)
        dp = [0] * (target+1)

        dp[0]= 0

        for i in range(1,n+1):
            for j in range(target,stones[i-1]-1,-1):
                    dp[j] = max(dp[j-stones[i-1]]+stones[i-1], dp[j])
        return sum(stones) - 2* dp[target]
