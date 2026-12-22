def fournumber(nums):
        n = len(nums)
        diff = defaultdict(list)
        for i in range(n-1):
            for j in range(i+1,n):
                diff1 = nums[i]-nums[j]
                diff2 = -diff1
                diff[diff1].append((i,j))
                diff[diff2].append((i,j))
        
        for k in range(n-1):
            for l in range(k+1,n):
                prod = nums[k] * nums[l]
                if prod in diff:
                    for i,j in diff[prod]:
                        if i!=k and i!=l and j!=k and j!=l:
                            return True
        
        return False
