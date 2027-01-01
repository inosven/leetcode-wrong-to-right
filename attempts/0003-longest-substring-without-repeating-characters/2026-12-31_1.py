class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left,right =0,0
        seen = set()
        n = len(s)
        ans =0
        while right < n:
            while right < n and s[right] not in seen:
                seen.add(s[right])
                right+=1
                ans = max(ans, len(seen))
            while right < n and s[right] in seen:
                seen.remove(s[left])
                left +=1
        return ans
