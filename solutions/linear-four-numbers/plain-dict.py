class Solution:
    def linearFourNum(self, nums):
        # nums[i] - nums[l] == nums[j] * nums[k], four distinct indices
        diffs = {}
        n = len(nums)
        for i in range(n - 1):
            for j in range(i + 1, n):
                diff1 = nums[i] - nums[j]
                diff2 = -diff1
                if diff1 not in diffs:
                    diffs[diff1] = []
                diffs[diff1].append((i, j))
                if diff2 != diff1:
                    if diff2 not in diffs:
                        diffs[diff2] = []
                    diffs[diff2].append((i, j))
        for k in range(n - 1):
            for l in range(k + 1, n):
                prod = nums[k] * nums[l]
                if prod in diffs:
                    for pair in diffs[prod]:
                        i = pair[0]
                        j = pair[1]
                        if i != k and i != l and j != k and j != l:
                            return True
        return False
