# Sensor Time Sync — 2026-12-23 attempt 1 (B, 25min; limit 20min)

# ---------- v1 ----------
# def sync(lidar, camera) -> list[int]:
#         n = len(lidar)
#         m = len(camera)
#         ans = [float('inf')] * n
#         j =0
#         for i in range(n):
#             while camera[j] < lidar[i]:
#                 j+=1
#
#             if lidar[i]-camera[j-1]<51:
#                 ans[i] = j-1
#             if camera[j] - lidar[i] < ans[i]:
#                 ans[i] = j
#
#         for index in ans:
#             if index ==float('inf'):
#                 index =-1
#         return ans

# ---------- v2: ans = [-1] * n; second if: `if camera[j] - lidar[i] < lidar[i]-camera[j-1]:`
# ---------- v3: `... and ans[i]!=-1:`
# ---------- v4: `... and camera[j] - lidar[i]<51:`
# ---------- v5: `if j-1>=0 and lidar[i]-camera[j-1]<51:` /
#                `if (j = 0 or camera[j] - lidar[i] < lidar[i]-camera[j-1]) and  camera[j] - lidar[i]<51:`  (then `==`)
# ---------- v6: `while camera[j] < lidar[i] and j<m:` /
#                `if (j == 0 or (j-1 >= 0 and camera[j] - lidar[i] < lidar[i]-camera[j-1])) and  camera[j] - lidar[i]<51:`
# ---------- v7 (last version Quan submitted; still IndexError when j reaches m) ----------
def sync(lidar, camera) -> list[int]:
        n = len(lidar)
        m = len(camera)
        ans = [-1] * n
        j =0 
        for i in range(n):
            while camera[j] < lidar[i] and j<m:
                j+=1
            
            if j-1>=0 and lidar[i]-camera[j-1]<51:
                ans[i] = j-1
            if (j == 0 or (j-1 >= 0 and j <n and camera[j] - lidar[i] < lidar[i]-camera[j-1])) and  camera[j] - lidar[i]<51:
                ans[i] = j

        return ans

# Coach's minimal fix (matches brute force on 20000 cases):
#     while j<m and camera[j] < lidar[i]:
#     if j < m and (j == 0 or camera[j] - lidar[i] < lidar[i]-camera[j-1]) and  camera[j] - lidar[i]<51:
