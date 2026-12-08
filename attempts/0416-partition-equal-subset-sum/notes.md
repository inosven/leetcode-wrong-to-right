# LC 416 Partition Equal Subset Sum

## 2026-11-17 · B · 25min

### 版本 1（二维）
- Bug 1（实现错，第一个出错点）：`if j > nums[i-1]` 少了等号，漏掉"只取这一个数凑出 j"。反例 `[1,1]` → False，应为 True。
- Bug 2（定义错）：`dp[i][j-nums[i-1]]` 应为 `dp[i-1][...]`。看本行 = 同一个数可重复取（完全背包），违反"前 i 个数，每个最多一次"。反例（修好 Bug 1 后）`[1,3]`：dp[1][2] = dp[1][1] = T（1 用两次）→ True，应为 False。
- 死代码：`if all(nums) is 0` —— 他想判断"全是 0"，但 `all(nums)` 是"都不为 0"，`is` 比较对象不比较值（`False is 0` 恒 False）。全 0 本来就由 `dp[i][0] = True` 覆盖（target=0）。
- 他担心 `dp[i][0]` 被 `dp[0][j] = False` 覆盖：那个循环从 j=1 开始，碰不到第 0 列。

### 版本 2（一维）
- Bug：`range(target+1, ...)` 起点越界（dp 最大下标 target），总和为偶数的输入都会 IndexError。改 `range(target, nums[i-1]-1, -1)`。倒序和下界都写对了。
- 倒序 invariant：更新 dp[j] 时 dp[j-x] 本轮还没改，仍是上一行 = 二维的 `dp[i-1][j-x]`；正序就退化成版本 1 的 Bug 2。

- 口诀：0/1 背包看上一行，完全背包看本行；`j == x` 表示只拿这一个数，等号不能漏。`range` 起点闭（要是合法下标）、终点开（写想要的最小值 - 1）。加特判前先用这个输入跑一遍 base case。

## 2026-12-06 · B · 10min（二刷，三版）

- 第 1 版（定义错）：注释定义"前 i 个数"对，但 dp 只开 n 行、取数用 `nums[i]`（应 n+1 行、`nums[i-1]`）→ 每行用的数错位，i = n 时 IndexError（官方示例 [1,5,11,5] 实测）。
- 第 2 版：改对（与暴力对拍 3000 组）。小点：dp 初始化 0，`0 or 0` 返回 int 0 而不是 False → 初始化成 False；j 从 1 起 dp[i][0] 没设 True，416 碰巧不影响（能平分时总有一半含 nums[0]），计数类背包会错。
- 第 3 版（一维，定义错，**老毛病：同 11-17 版本 1 Bug 2，反例都一样**）：j 正序 → dp[j−num] 已是本行值，同一个数用多次（完全背包）。反例 [1,3] → True（应 False）。改 `range(target, nums[i-1]-1, -1)`，对拍 3000 组一致。
- 口诀：定义"前 i 个"就开 n+1 行、第 i 个数是 nums[i−1]；0/1 背包倒序、完全背包正序——问"要的是上一行还是本行"（64 要本行左格所以正序，416 要上一行左上所以倒序）。
- 复杂度：二维 O(n·target) / O(n·target)；一维 O(n·target) / O(target)。改进：`for num in nums`；dp[target] 为 True 提前返回；最大数 > target 直接 False。
- 数据放大：target 很大时用 bitset `bits |= bits << num`（Python 大整数一次处理所有 j）。

## 2026-12-07 · A · 10min（三刷，二维）

- 正确，对拍 4000 组一致。n+1 行、`nums[i-1]`、看上一行都对，前两次的错没再犯。
- 小隐患（同 12-06）：j 从 1 起，`dp[i][0]`（i ≥ 1）一直是 False，与"前 i 个数能否凑出 j"的定义不符（一个不取就能凑出 0）。[1,2] 的 dp[2][2] 应 True 却是 False。416 碰巧不影响：能平分时总有一半含 nums[0]。改 `range(target+1)`。
- 手跑：未说明。
- 复杂度：O(n·target) / O(n·target)。改进：一维倒序 O(target)。
- 一维版（同一次）：倒序写对，12-06 的正序错没再犯。改进：`for num in nums`；dp[target] 为 True 提前返回。
