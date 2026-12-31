class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        write = 0
        n= len(nums)
        while write < n:
            while write < n and nums[write]!=0:
                write +=1
            read = write+1 
            while read < n and nums[read]==0:
                read +=1
            nums[write] = nums[read]
            write +=1
            read +=1
