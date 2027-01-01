# LC 3 Longest Substring Without Repeating Characters

https://leetcode.com/problems/longest-substring-without-repeating-characters/

## 2026-12-31 · C · 15min（做过但日记无记录，first 否；忘了，先看题解）

- 看题解（for + while 缩左）时问"left 在干啥"：子串要连续，重复字符在窗口中间时，它左边的也得一起出去；`"abcb"` trace。
- 口述：窗口 = 无重复子串，right 扩，违规缩 left，set 记窗口字符，记最大长度。
- 自己写：外层 while + 两个内层 while（扩 / 缩），对。5 例 3/1/3/0/1，对拍 20000 组一致。
- 手跑：seen 每步对，但没记 left / ans，跑到第二个 c 停，没写 return。
- Quan 自评 C（看了题解才想起来）。
- 改进：for right + 一个 while 缩左（缩 → 扩 → 更新）；dict 记最后位置 `left = max(left, last[ch] + 1)`（`"abba"` 说明为何取 max）。两版存 solutions。
- 口诀：for 扩右，while 不合法缩左，合法后更新答案；最长在缩完后更新，最短在 while 里更新。
