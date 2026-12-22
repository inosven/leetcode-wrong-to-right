# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
    
    def catch(grid, sr, sc, truck):
        rows = len(grid)
        cols = len(cols)

        directions = [(-1,0),(1,0),(0,-1),(0,1)]
        maxt = len(truck)
        minD = 0
        for r,c in truck:
            dist = abs(r-sr) + abs(c-sc)
            minD = min(minD,dist)
        if minD > maxt:
            return -1


        q = deque()

        q.append((sr,sc))

        t = 0
        while q:
            size = len(q)
            for _ in range(size):
                r,c = q.popleft()
                if grid[r][c] == '#':
                    continue
                grid[r][c] = '#'
                if [r,c] in truck:
                    return truck[t:].index([r,c])
                for dr,dc in directions:
                    nr,nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] = '.':
                        q.append((nr,nc))
            i+=1
        return False

# Quan 说明的本意：if [r,c] in truck[t:]:
