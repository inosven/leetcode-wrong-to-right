# 先贴的版本（Quan 让我讲解；原样运行就是对的）
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        ans = []
        q = deque()
        for i in range(len(nums)):
            while q and nums[i] > q[-1]:
                q.pop()
            q.append(nums[i])

            if i >=k-1:
                ans.append(q[0])
                if nums[i-k+1] == q[0]:
                    q.popleft()
        return ans


# 自己写的 MonoQueue 版本（有 bug：第一个循环推了全部 nums；q[0] 不能下标）
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = MonoQueue()

        ans = []
        for num in nums:
            q.push(num)
        ans.append(q[0])
        for i in range(k, len(nums)):
            q.pop(nums[i-k])
            q.push(nums[i])
            ans.append(q[0])
        return ans

class MonoQueue:

    def __init__(self):
        self.q = deque()

    def pop(self,value):
        if self.q and value == self.q[0]:
            self.q.popleft()
    
    def push(self,value):
        while self.q  and value > self.q[-1]:
            self.q.pop()
        self.q.append(value)
    
    def get_max_val(self):
        return self.q[0]
