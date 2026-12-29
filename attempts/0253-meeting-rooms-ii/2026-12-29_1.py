# v1
def mostBooked( meetings: list[list[int]]) -> int:
        meetings = sorted(meetings key = lambda x:x[0])
        rightend = meetings[0][1]
        ans = 1
        for meeting in meetings[1:]:
            if meeting[0] > rightend:
                ans+=1
            else:
                rightend = meeting[1]
        return ans

# v2
class Solution:
    def mostBooked(self, n: int, meetings: list[list[int]]) -> int:
        meetings = sorted(meetings key = lambda x:x[0])
        rightend = meetings[0][1]
        ans = 1
        for meeting in meetings[1:]:
            if meeting[0] > rightend:
                ans+=1
                rightend = max(rightend,meeting[1])
            else:
                rightend = meeting[1]
        return ans

# v3
        meetings = sorted(meetings key = lambda x:x[0])
        rightend = meetings[0][1]
        ans = 1
        for meeting in meetings[1:]:
            if meeting[0] < rightend:
                ans+=1
                rightend = min(rightend,meeting[1])
            else:
                rightend = meeting[1]
        return ans

# v4
        meetings = sorted(meetings key = lambda x:x[0])
        rightend = [meetings[0][1]]
        ans = 1
        for meeting in meetings[1:]:
            for right in rightend:
                if meeting[0] > right:
                    right = max(right, meeting[1])
            ans+=1
            rightend.append(meeting[1])

        return ans

# v5
        for meeting in meetings[1:]:
            for right in rightend:
                if meeting[0] >= right:
                    rightend.remove(right)
                    right = max(right, meeting[1])
                    rightend.append(right)
            ans+=1
            rightend.append(meeting[1])

        return ans

# v6
        meetings = sorted(meetings key = lambda x:x[0])
        rightend = [meetings[0][1]]

        for meeting in meetings[1:]:
            found = False
            for i in rightend:
                if meeting[0] >= rightend[i]:
                    rightend[i] = max(rightend[i], meeting[1])
                    found = True
                    break
            if not found:
                rightend.append(meeting[1])
        return ans

# v7
        meetings = sorted(meetings key = lambda x:x[0])
        rightend = [meetings[0][1]]

        for meeting in meetings[1:]:
            found = False
            for i in range(len(rightend)):
                if meeting[0] >= rightend[i]:
                    rightend[i] = max(rightend[i], meeting[1])
                    found = True
                    break
            if not found:
                rightend.append(meeting[1])
        return len(rightend)
