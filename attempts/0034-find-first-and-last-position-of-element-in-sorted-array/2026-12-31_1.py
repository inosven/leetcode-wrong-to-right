class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def lower_bound(x):
            left = 0
            right = len(nums)
            while left < right:
                mid = (left+right) //2
                if nums[mid] < x:
                    left = mid + 1
                else:
                    right =mid
            return left
        
        left = lower_bound(target)
        if left>=len(nums) or  nums[left] != target :
            return [-1,-1]
        right = lower_bound(target+1) - 1
        return [left, right]
