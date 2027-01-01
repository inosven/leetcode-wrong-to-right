# LC 3 — 滑动窗口 + dict 记最后出现位置，left 直接跳
# left = max(left, last[ch] + 1)：取 max 是因为 last[ch] 可能在窗口左边（已经出窗口），left 不能往回退
# 时间 O(n)，空间 O(字符集)


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last = {}
        left = 0
        ans = 0
        for right in range(len(s)):
            ch = s[right]
            if ch in last:
                left = max(left, last[ch] + 1)
            last[ch] = right
            ans = max(ans, right - left + 1)
        return ans
