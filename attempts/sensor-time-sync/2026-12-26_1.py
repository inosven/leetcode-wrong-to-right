# Sensor Time Sync — 2026-12-26 (B, 15min; limit 20min)
# Verbatim. First run on the example: [[0], [1], [3], -1]
#   1. best_inx = [j-1]   <- list, should be j-1
#   2. def sync(lidar, camera) inside class Solution without self
#      (Solution().sync(l, c) -> TypeError); the given signature is a top-level function.
# Algorithm correct: j definition, both guards, best = 51 sentinel, strict <.
# With the two fixes: 20000 random cases match brute force.

class Solution:
    def sync(lidar: list[int], camera: list[int]) -> list[int]:
        n = len(lidar)
        m = len(camera)

        j = 0
        ans = []
        for i in range(n):
            while j < m and camera[j]<lidar[i]:
                j+=1
            best = 51
            best_inx = -1

            if j > 0:
                diff1 = abs(camera[j-1] - lidar[i])
                if diff1 < best:
                    best = diff1
                    best_inx = [j-1]
            if j < m:
                diff2 = abs(camera[j] - lidar[i])
                if diff2 < best:
                    best = diff2
                    best_inx = j
     

            ans.append(best_inx)
        return ans
