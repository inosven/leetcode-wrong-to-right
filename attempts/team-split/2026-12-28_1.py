class Solution:
    def team_split(scores) -> int:    
        # dp[i][j][k] # 考虑前i个人装包容量为j的背包，选了k个人的的最大值
        target = sum(scores)//2
        n = len(scores)//2
        dp = [[[float('-inf')] * (n+1) for _ in range(target+1)] for _ in range(2*n +1)]

        for i in range(2*n+1):
            for j in range(target+1):
                dp[i][j][0] = 0

        for i in range(1,2*n+1):
            for j in range(1,target+1):
                for k in range(1,n+1):
                    if j-scores[i-1]>=0:
                        dp[i][j][k] = max(dp[i-1][j-scores[i-1]][k-1]+ scores[i-1], dp[i-1][j][k])
                    else:
                        dp[i][j][k] = dp[i-1][j][k]
        return sum(scores)- 2 * dp[2*n][target][n]
