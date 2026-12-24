# Linear Four Numbers — 2026-12-23 attempt 1 (B, 10min)
# As first submitted. Line `for l in range(l+1,n):` -> UnboundLocalError (should be k+1);
# Quan fixed it to `for l in range(k+1,n):` after being asked to trace that line.
    diff = defaultdict(list)
    n = len(nums)
    for i in range(n-1):
        for j in range(i+1,n):
            diff1 = nums[i]-nums[j]
            diff2 = -diff1
            diff[diff1].append((i,j))
            diff[diff2].append((i,j))
    
    for k in range(n-1):
        for l in range(l+1,n):
            prod = nums[k] * nums[l]
            if prod in diff:
                for i,j in diff[prod]:
                    if i!=k and i!=l and j!=k and j!=l:
                        return True
    return False
