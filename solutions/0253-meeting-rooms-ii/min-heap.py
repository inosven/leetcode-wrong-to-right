import heapq


class Solution:
    def minMeetingRooms(self, intervals: list[list[int]]) -> int:
        intervals = sorted(intervals, key=lambda x: x[0])
        ends = []  # end time of the last meeting in each room
        for interval in intervals:
            if ends and ends[0] <= interval[0]:
                heapq.heapreplace(ends, interval[1])  # reuse the room that frees first
            else:
                heapq.heappush(ends, interval[1])  # open a new room
        return len(ends)
