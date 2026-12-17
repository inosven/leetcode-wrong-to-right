class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key=lambda x:x[0])
        cur_right = intervals[0][1]
        cur_left = intervals[0][0]
        ans = []
        for interval in intervals[1:]:
            if interval[0] <= cur_right:
                cur_right = max(cur_right, interval[1])
            else:
                ans.append([cur_left,cur_right])
                cur_left = interval[0]
                cur_right = interval[1]
        ans.append([cur_left,cur_right])
        return ans
