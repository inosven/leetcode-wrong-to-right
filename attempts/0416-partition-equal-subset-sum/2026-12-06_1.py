# LC 416 Partition Equal Subset Sum
# https://leetcode.com/problems/partition-equal-subset-sum/
# 日期: 2026-12-06 | 章节: 动态规划 | 结果: B | 用时: 10min（二刷，三版）

# 第 1 版：二维
class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        # dp[i][j]：考虑前i个数，能否凑出j
        total = sum(nums)
        if total%2!=0:
            return False
        target = total//2
        n = len(nums)
        dp = [[0] * (target+1) for _ in range(n)]

        dp[0][0] = True

        for i in range(1,n+1):
            for j in range(1,target+1):
                if j-nums[i] >=0:
                    dp[i][j] = dp[i-1][j-nums[i]] or dp[i-1][j]
                else:
                    dp[i][j] = dp[i-1][j]
        return dp[n][target]


# 第 2 版：二维（改对）
class Solution2:
    def canPartition(self, nums: list[int]) -> bool:
        # dp[i][j]：考虑前i个数，能否凑出j
        total = sum(nums)
        if total%2!=0:
            return False
        target = total//2
        n = len(nums)
        dp = [[0] * (target+1) for _ in range(n+1)]

        dp[0][0] = True

        for i in range(1,n+1):
            for j in range(1,target+1):
                if j-nums[i-1] >=0:
                    dp[i][j] = dp[i-1][j-nums[i-1]] or dp[i-1][j]
                else:
                    dp[i][j] = dp[i-1][j]
        return dp[n][target]


# 第 3 版：一维（只贴了核心部分）
class Solution3:
    def canPartition(self, nums: list[int]) -> bool:
        total = sum(nums)
        if total%2!=0:
            return False
        target = total//2
        n = len(nums)
        dp = [False] * (target+1)

        dp[0] = True

        for i in range(1,n+1):
            for j in range(nums[i-1],target+1):
                    dp[j] = dp[j] or dp[j-nums[i-1]]
        return dp[target]
