# LC 416 Partition Equal Subset Sum
# https://leetcode.com/problems/partition-equal-subset-sum/
# 日期: 2026-12-07 | 章节: 动态规划 | 结果: A | 用时: 10min（三刷）

class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        total = sum(nums)
        if total %2!=0:
            return False
        target = total//2

        # dp[i][j] backpack size J can be reached by using first i element
        dp = [[False] * (target+1) for _ in range(len(nums)+1)] 

        dp[0][0] = True

        for i in range(1,len(nums)+1):
            for j in range(1,target+1):
                if j-nums[i-1] >=0:
                    dp[i][j] = dp[i-1][j-nums[i-1]] or dp[i-1][j]
                else:
                    dp[i][j] = dp[i-1][j]
        
        return dp[len(nums)][target]


# 一维版（正确，同一次，不另计成绩）
class Solution2:
    def canPartition(self, nums: list[int]) -> bool:
        total = sum(nums)
        if total %2!=0:
            return False
        target = total//2

        # dp[i][j] backpack size J can be reached by using first i element
        dp = [False] * (target+1)

        dp[0] = True

        for i in range(1,len(nums)+1):
            for j in range(target, nums[i-1]-1, -1):
                    dp[j] = dp[j-nums[i-1]] or dp[j]
        
        return dp[target]
