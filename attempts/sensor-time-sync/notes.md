# Sensor Time Sync（传感器时间同步，非 LeetCode 题，Zoox）

题目：两个升序毫秒时间戳数组 `lidar`、`camera`。对每个 lidar 帧返回时间最近的 camera 帧下标；差 > 50 ms 返回 -1；一样近取较早的帧。长度 ≤ 1e5，可能为空。签名 `def sync(lidar, camera) -> list[int]`。
例：`lidar=[100,205,300,420]`，`camera=[90,160,250,260,480]` → `[0,1,3,-1]`。
相似 LC：475 Heaters（最像）、35 Search Insert Position、658 Find K Closest Elements。

## 2026-12-22 · C · 15min（新题；23:00 后）

- 口述：打字。双指针、两边从左往右扫；lidar 升序所以 j 不用退；camera 帧可以被多个 lidar 重复用；边界提到"走到最后一个"。复杂度说"比 N 高一点"（应为 O(n+m)）。
- 没写出代码。思路改成"从 lidar[1] 开始，找每个 lidar 左边第一个比它小的、右边第一个比它大的"，自己觉得不对，要答案。
- 卡点：
  1. "左边第一个比它小 / 右边第一个比它大"找的是 **camera** 里的，不是 lidar 里的；而且从 lidar[0] 开始，lidar[0] 也要答案。
  2. 候选只有两个：`j` = 第一个 `camera[j] >= t`，和 `j-1`。不用"往左找、往右找"两次扫，一个 j 就同时给出两边。
  3. 边界：`j == 0` 没有左候选；`j == m` 没有右候选；camera 为空全 -1。平局用严格 `<` 先比左边，就自动取较早帧。
- signal：两个有序数组、对每个找"最近" → 一个指针只往前走，候选是插入点两侧（j-1, j）。
- 口诀：插入点两边各看一眼；指针跟着有序的那边只进不退。
- 复杂度：O(n + m) / O(1) 额外（不算答案）。另一种：对每个 lidar `bisect_left(camera, t)`，O(n log m)，lidar 无序时也能用。
- 数据放大：1e5 / 1e5 双指针一趟就够；流式（帧实时到达）时 camera 存一个小窗口（最近 50 ms 内），lidar 来了只看窗口，或等下一帧 camera 到了再定右候选。
- 解答：solutions/two-pointers.py，与暴力对拍 20000 组一致（camera 时间戳互不相同）。
