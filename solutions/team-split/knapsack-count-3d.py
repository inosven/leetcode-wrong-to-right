# Team Split: 3D version (Quan's code after fixes).
# dp[i][j][k] = first i people, capacity j, exactly k chosen -> max sum (-inf if impossible).

def team_split(nums):
        n = len(nums)//2

        target = sum(nums)//2


        dp = [[[float('-inf')] * (n+1) for _ in range(target +1)] for _ in range(2*n+1)]

        for j in range(target+1):
            for i in range(2*n+1):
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


if __name__ == "__main__":
    assert team_split([1, 2, 3, 4]) == 0
    assert team_split([3, 9, 7, 3]) == 2
    assert team_split([10, 1, 1, 1]) == 9
    assert team_split([1, 5]) == 4
    print("ok")
