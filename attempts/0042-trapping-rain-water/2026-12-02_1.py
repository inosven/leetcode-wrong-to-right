# LC 42 Trapping Rain Water
# https://leetcode.com/problems/trapping-rain-water/
# 日期: 2026-12-02 | 章节: 单调栈 | 结果: B | 用时: 15min（二刷，单调栈）

class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)
        
        stack = []
        stack.append(0)
        
        i = 1
        area=0
        while i < n:
            while len(stack)>=2 and height[i] >= height[stack[-1]]:
                mid_height = height[stack.pop()]
                right_height = height[i]
                right_pos = i
                left_pos = stack.pop()
                left_height = height[left_pos]
                h = min(left_height,right_height) - mid_height
                w = right_pos-left_pos - 1
                area += h * w
            stack.append(i)
            i+=1
        return area
