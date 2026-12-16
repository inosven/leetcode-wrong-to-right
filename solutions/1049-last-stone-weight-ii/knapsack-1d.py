# LC 1049 Last Stone Weight II
# Split stones into two piles; answer = difference. Make the smaller pile
# as close to sum // 2 as possible: 0/1 knapsack, capacity = sum // 2.
# dp[j] = max total weight <= j (all-zero init means "at most", not "exactly").
# Time O(n * sum), space O(sum).
from typing import List


class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        total = sum(stones)
        target = total // 2
        dp = [0] * (target + 1)
        for stone in stones:
            for j in range(target, stone - 1, -1):   # backwards: each stone once
                dp[j] = max(dp[j], dp[j - stone] + stone)
        return total - 2 * dp[target]
