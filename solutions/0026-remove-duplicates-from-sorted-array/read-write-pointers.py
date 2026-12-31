# LC 26 Remove Duplicates from Sorted Array — 读写双指针
# invariant：nums[0, write) 是去重结果，nums[write-1] 是保留的最后一个
# 时间 O(n)，空间 O(1)；推广到 LC 80：把 write-1 换成 write-2，初始值改 2


class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        write = 1
        for read in range(1, len(nums)):
            if nums[read] != nums[write - 1]:
                nums[write] = nums[read]
                write += 1
        return write
