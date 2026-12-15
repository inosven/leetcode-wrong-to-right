class Solution:
    def hasLinear(self, nums: list[int]) -> bool:
        n = len(nums)
        product = {}
        for i in range(n-1):
            for j in range(i+1,n):
                res = nums[i] * nums[j]
                if res not in product:
                    product[res] = []
                product[res].append((i,j))

        for i in range(n-1):
            for j in range(i+1,n):
                diff1 = nums[i] - nums[j]
                diff2 =  nums[j] - nums[i]
                if diff1 in product:
                    for k,l in product[diff1]:
                        if k!=i and k!=j and l!=i and l!=j:
                            return True
                if diff2 in product:
                    for k,l in product[diff2]:
                        if k!=i and k!=j and l!=i and l!=j:
                            return True
        return False
                

if __name__ == "__main__":
    tests = [
        ([2, 3, 7, 1], True),
        ([2, 2, 5, 1], True),
        ([5, 2, 1, 0], False),
        ([1, 2, 4], False),
        ([-1, 3, -4, -1], True),
    ]
    s = Solution()
    for nums, expected in tests:
        got = s.hasLinear(nums)
        if got == expected:
            mark = "OK"
        else:
            mark = "FAIL"
        print(mark, nums, "got", got, "expected", expected)
