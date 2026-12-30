class Solution:
    def minMeetingRooms(self, intervals: list[list[int]]) -> int:
        # Quan's 12-29 v7 with the comma fixed: one slot per room, O(n * rooms)
        intervals = sorted(intervals, key=lambda x: x[0])
        rightend = [intervals[0][1]]
        for meeting in intervals[1:]:
            found = False
            for i in range(len(rightend)):
                if meeting[0] >= rightend[i]:
                    rightend[i] = meeting[1]
                    found = True
                    break
            if not found:
                rightend.append(meeting[1])
        return len(rightend)
