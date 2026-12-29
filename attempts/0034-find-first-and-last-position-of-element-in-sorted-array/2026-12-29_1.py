# v1
class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def lower_bound(target):
            left = 0
            right = len(nums)
            while left < right:
                mid = (left + right)//2
                if nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid
            return left
        left = lower_bound(target)
        right = lower_bound(target+1)-1
        return [left,right] if left != len(nums) else [-1,-1]

# v2
class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def lower_bound(target):
            left = 0
            right = len(nums)
            while left < right:
                mid = (left + right)//2
                if nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid
            return left
        left = lower_bound(target)
        right = lower_bound(target+1)-1
        if left == len(nums):
            return [-1,-1]
        if nums[left] == target:
            return [left,right]
        else:
            return [-1,-1]
