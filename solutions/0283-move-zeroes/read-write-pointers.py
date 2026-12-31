# LC 283 Move Zeroes — 读写双指针
# invariant：[0, write) 全是非 0 且保持原顺序；read 扫全数组，遇非 0 就和 write 交换
# 时间 O(n)，空间 O(1)


class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        write = 0
        for read in range(len(nums)):
            if nums[read] != 0:
                temp = nums[write]
                nums[write] = nums[read]
                nums[read] = temp
                write += 1
