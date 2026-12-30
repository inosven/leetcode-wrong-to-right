def fournumbers(self, nums):

        n = len(nums)
        diff = defaultdict(list)
        for i in range(n-1):
            for j in range(i+1,n):
                diff1 = nums[i] - nums[j]
                diff2 = -diff1
                diff[diff1].append((i,j))
                diff[diff2].append((j,i))

        for k in range(n-1):
            for l in range(l+1,n):
                prod = nums[k] * nums[l]
                if prod in diff:
                    for i,j in diff[prod]:
                        if i!=k and i!=l and j!=k and j!=l:
                            return True
        return False
