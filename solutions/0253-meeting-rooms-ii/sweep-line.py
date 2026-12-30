class Solution:
    def minMeetingRooms(self, intervals: list[list[int]]) -> int:
        events = []
        for interval in intervals:
            events.append((interval[0], 1))
            events.append((interval[1], -1))
        # same time: -1 sorts before +1, so a room frees before it is reused
        events.sort()
        cur = 0
        best = 0
        for event in events:
            cur += event[1]
            best = max(best, cur)
        return best
