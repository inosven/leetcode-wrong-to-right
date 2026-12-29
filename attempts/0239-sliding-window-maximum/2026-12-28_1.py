class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        q = deque()
        ans = []
        for i,num in enumerate(nums):
            while q and num >= q[-1][0]:
                q.pop()
            q.append((num,i))
            if q[0][1] <= i - k:
                q.popleft()
            if q[0][1] > i - k and i >=k-1:
                ans.append(q[0][0])
        return ans
