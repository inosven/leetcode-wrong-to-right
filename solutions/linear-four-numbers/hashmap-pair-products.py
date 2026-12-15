# y = a*x + b 四个值：nums[i] = nums[j] * nums[k] + nums[l]，四个下标互不相同
# 移项：nums[i] - nums[l] = nums[j] * nums[k]
# 积那边建表：key = 积，value = 下标对的 list；差那边枚举有序对去查
# 时间期望 O(n^2)（理论最坏 O(n^3)），空间 O(n^2)
class Solution:
    def hasLinear(self, nums: list[int]) -> bool:
        n = len(nums)
        product = {}
        for j in range(n - 1):
            for k in range(j + 1, n):
                res = nums[j] * nums[k]
                if res < -20000 or res > 20000:   # 差不可能超出这个范围
                    continue
                if res not in product:
                    product[res] = []
                product[res].append((j, k))

        for i in range(n):
            for l in range(n):
                if i == l:
                    continue
                diff = nums[i] - nums[l]
                if diff in product:
                    for j, k in product[diff]:
                        if j != i and j != l and k != i and k != l:
                            return True
        return False
