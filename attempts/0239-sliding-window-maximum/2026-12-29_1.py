class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
    
        q = deque()
        ans = []
        for i,num in enumerate(nums):
            while q and num >= nums[q[-1]]:
                q.pop()
            q.append(i)
            if q[0] <= i -k:
                q.popleft()
            if i >= k-1:
                ans.append(nums[q[0]])
        return ans
import random
