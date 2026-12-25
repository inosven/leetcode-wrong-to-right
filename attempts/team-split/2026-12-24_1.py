# Team Split — 2026-12-24 attempt 1 (B; Quan reported 25min; off-list, new problem)

# ---------- v1 (as first submitted) ----------
#         n = len(nums)
#
#         target = sum(nums)//2
#
#
#         dp = [[[float('-inf')] * (target+1) for _ in range(2*n+1)] for _ in range(n+1)]
#
#         for j in range(target+1):
#             dp[0][j][0] = 0
#
#         for k in range(n+1):
#             for i in range(1,2*n+1):
#                 for j in range(target+1):
#                     if j>=nums[i-1]:
#                         dp[i][j][k] = max(dp[i-1][j-nums[i-1]][k-1]+nums[i-1], dp[i-1][j][k])
#                     else:
#                         dp[i][j][k] = dp[i-1][j][k]
#
#         ans = dp[2*n][target][n]
#         return sum(nums)- 2*ans

# ---------- last version Quan pasted (init starts at i = 1, so dp[0][j][0] stays -inf:
#            [1, 5] returns inf, expected 4; fix: `for i in range(2*n+1)`) ----------
        n = len(nums)//2

        target = sum(nums)//2


        dp = [[[float('-inf')] * (n+1) for _ in range(target +1)] for _ in range(2*n+1)]

        for j in range(target+1):
            for i in range(1,2*n+1):
                dp[i][j][0] = 0
        
        for k in range(1,n+1):
            for i in range(1,2*n+1):
                for j in range(target+1):
                    if j>=nums[i-1]:
                        dp[i][j][k] = max(dp[i-1][j-nums[i-1]][k-1]+nums[i-1], dp[i-1][j][k])
                    else:
                        dp[i][j][k] = dp[i-1][j][k]

        ans = dp[2*n][target][n]
        return sum(nums)- 2*ans
