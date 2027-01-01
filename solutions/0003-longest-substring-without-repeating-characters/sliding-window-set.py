# LC 3 Longest Substring Without Repeating Characters — 滑动窗口 + set
# invariant：每次 while 结束后，s[left:right] 无重复且不含 s[right]；加入后 s[left:right+1] 无重复
# 时间 O(n)（left、right 各走最多 n 步），空间 O(字符集)


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        left = 0
        ans = 0
        for right in range(len(s)):
            while s[right] in seen:          # 违反条件：从左边缩，直到 s[right] 不重复
                seen.remove(s[left])
                left += 1
            seen.add(s[right])               # 扩：把 s[right] 放进窗口
            ans = max(ans, right - left + 1) # 窗口合法，更新答案
        return ans
