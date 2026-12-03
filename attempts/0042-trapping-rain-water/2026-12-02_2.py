# LC 42 Trapping Rain Water
# https://leetcode.com/problems/trapping-rain-water/
# 日期: 2026-12-02 | 章节: 双指针 | 结果: B | 用时: 5min（二刷，双指针）

class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)
        left = 0
        right = n-1
        left_max = 0
        right_max = 0
        water = 0
        while left <= right:
            if left_max <=right_max:
                left_max = max(height[left],left_max)
                water += left_max - height[left]
                left +=1
            else:
                right_max = max(height[right],right_max)
                water += right_max - height[right]
                right -=1
        return water
