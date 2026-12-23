# Sensor Time Sync (non-LeetCode, Zoox)
# lidar, camera: ascending ms timestamps. For each lidar[i], return the index of the
# nearest camera frame; gap > 50 ms -> -1; tie -> earlier frame.
# Two pointers: j = first camera frame >= lidar[i]; candidates j-1 and j. O(n + m).


def sync(lidar, camera):
    ans = []
    m = len(camera)
    j = 0
    for i in range(len(lidar)):
        t = lidar[i]
        # lidar is ascending, so j never needs to move back
        while j < m and camera[j] < t:
            j += 1
        best = -1
        bestgap = 51                 # anything > 50 does not count
        if j - 1 >= 0:               # left candidate: last frame < t
            gap = t - camera[j - 1]
            if gap < bestgap:
                best = j - 1
                bestgap = gap
        if j < m:                    # right candidate: first frame >= t
            gap = camera[j] - t
            if gap < bestgap:        # strict <, so a tie keeps the earlier frame
                best = j
                bestgap = gap
        ans.append(best)
    return ans


if __name__ == "__main__":
    assert sync([100, 205, 300, 420], [90, 160, 250, 260, 480]) == [0, 1, 3, -1]
    assert sync([1, 2], []) == [-1, -1]
    assert sync([], [1]) == []
    assert sync([100], [50, 150]) == [0]      # tie -> earlier
    print("ok")
