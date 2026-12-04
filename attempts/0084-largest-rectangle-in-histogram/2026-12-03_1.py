# LC 84 Largest Rectangle in Histogram
# https://leetcode.com/problems/largest-rectangle-in-histogram/
# 日期: 2026-12-03 | 章节: 单调栈 | 结果: B | 用时: 10min

class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        stack = []

        heights.append(0)
        heights.insert(0,0)
        n = len(heights)
        area = 0
        for i in range(n):
            while stack and heights[stack[-1]] > heights[i]:
                mid = heights[stack.pop()]
                if not stack:
                    break
                left_pos = stack.pop()
                right_pos = i
                area = max(area, (right_pos-left_pos-1)*mid)
            stack.append(i)
        return area
