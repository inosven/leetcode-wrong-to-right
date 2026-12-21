def linearFourNum(self, nums):
        diffs = defaultdict(list)
        n = len(nums)
        for i in range(n-1):
            for j in range(1,n):
                diff1 = nums[i] - nums[j]
                diff2 = -diff1
                diffs[diff1].append((i,j))
                diffs[diff2].append((i,j))
        
        for k in range(n-1):
            for l in range(1,n):
                prod = nums[k] * nums[l]
                if diffs[prod]:
                    for i,j in diffs[prod]:
                        if i!=k and i!=l and j!=k and j!=l:
                            return True
        return False
