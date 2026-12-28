# LC 239 Sliding Window Maximum
# 单调队列存值：q 从左到右不增，q[0] 是当前窗口最大值。
# push 用严格 >，相等的值都留着；否则按值踢头会踢错（反例 [3,3,1], k=2）。
# 时间 O(n) 均摊，空间 O(k)
from collections import deque
from typing import List


class MonoQueue:
    def __init__(self):
        self.q = deque()

    def push(self, value):
        while self.q and value > self.q[-1]:   # 踢尾：比新来的小的以后没用
            self.q.pop()
        self.q.append(value)

    def pop(self, value):
        if self.q and value == self.q[0]:      # 踢头：离开窗口的数只可能在队头
            self.q.popleft()

    def get_max_val(self):
        return self.q[0]


class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = MonoQueue()
        ans = []
        for i in range(k):                     # 先建第一个窗口，只推 k 个
            q.push(nums[i])
        ans.append(q.get_max_val())
        for i in range(k, len(nums)):
            q.pop(nums[i - k])                 # nums[i-k] 刚掉出窗口
            q.push(nums[i])
            ans.append(q.get_max_val())
        return ans
