# LC 454 4Sum II
# https://leetcode.com/problems/4sum-ii/
# 日期: 2026-12-09 | 章节: 哈希表 | 结果: B | 用时: 10min（三刷）
# 原样保留（含 bug）：nums2[i] 应 nums2[j]

class Solution:
    def fourSumCount(self, nums1: list[int], nums2: list[int], nums3: list[int], nums4: list[int]) -> int:
        sum2 = {}

        for i in range(len(nums1)):
            for j in range(len(nums2)):
                total = (nums1[i]+nums2[i])
                sum2[total] = sum2.get(total,0) + 1

        ans = 0
        for k in range(len(nums3)):
            for l in range(len(nums4)):
                target = - (nums3[k] + nums4[l])
                if target in sum2:
                    ans += sum2[target]
        return ans
