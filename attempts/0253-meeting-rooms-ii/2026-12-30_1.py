# v1 房间列表版（练习，未手跑，不计分）
class Solution:
    def mostBooked(self, n: int, meetings: list[list[int]]) -> int:
        rightends = []
        rightends.append(meetings[0][1])
        meetings.sort(key=lamda x:x[0])
        for meeting in meetings[1:]:
            for i in range(len(rightends)):
                if meeting[0] >= rightends[i]:
                    rightends[i] = meeting[1]
                    break
                elif meeting[0] < all(rightends):
                    rightends.append(meeting[1])

        return len(rightends)


# v2 最小堆版（计分）
class Solution:
    def mostBooked(self, n: int, meetings: list[list[int]]) -> int:
        meetings.sort(key=lambda x:x[0])

        rightends = []
        heapq.heappush(rightends)
        for meeting in meetings[1:]:
            if meeting[0] >= rightends[-1]:
                rightends[-1] = meeting[1]
                heapq.heapify(rightends)
            else:
                rightends.append(meeting[1])

        return len(rightends)


# v3 最小堆版（只改 heappush 参数）
class Solution:
    def mostBooked(self, n: int, meetings: list[list[int]]) -> int:
        meetings.sort(key=lambda x:x[0])

        rightends = []
        heapq.heappush(meetings[0][1])
        for meeting in meetings[1:]:
            if meeting[0] >= rightends[-1]:
                rightends[-1] = meeting[1]
                heapq.heapify(rightends)
            else:
                rightends.append(meeting[1])

        return len(rightends)
