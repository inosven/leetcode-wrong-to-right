# LC 239 Sliding Window Maximum
# 单调队列存下标：nums[q[...]] 从左到右不增；q[0] <= i - k 说明队头已离开窗口。
# 按位置判断过期，不依赖重复值的处理方式。
# 时间 O(n) 均摊，空间 O(k)
from collections import deque
from typing import List


class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()
        ans = []
        for i in range(len(nums)):
            while q and nums[i] >= nums[q[-1]]:   # 踢尾
                q.pop()
            q.append(i)
            if q[0] <= i - k:                     # 踢头：过期
                q.popleft()
            if i >= k - 1:
                ans.append(nums[q[0]])
        return ans
