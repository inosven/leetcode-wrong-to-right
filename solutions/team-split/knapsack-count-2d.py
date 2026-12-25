# Team Split (non-LeetCode, Zoox): 2n people, two teams of exactly n, minimize |sum difference|.
# dp[j][k] = max sum <= j using exactly k people (-inf if impossible). Items outer; j and k descending.
# O(n^2 * S) time, O(n * S) space.

def team_split(nums):
    n = len(nums) // 2
    target = sum(nums) // 2
    dp = [[float('-inf')] * (n + 1) for _ in range(target + 1)]
    for j in range(target + 1):
        dp[j][0] = 0
    for x in nums:
        for j in range(target, x - 1, -1):
            for k in range(n, 0, -1):
                dp[j][k] = max(dp[j][k], dp[j - x][k - 1] + x)
    return sum(nums) - 2 * dp[target][n]


if __name__ == "__main__":
    assert team_split([1, 2, 3, 4]) == 0
    assert team_split([3, 9, 7, 3]) == 2
    assert team_split([10, 1, 1, 1]) == 9
    assert team_split([1, 5]) == 4
    print("ok")
