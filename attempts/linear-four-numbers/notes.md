# Linear Four Numbers（y = a·x + b 四个值，非 LeetCode 题）

题目：给 `nums`，问是否存在 4 个互不相同的下标 i, j, k, l 使 `nums[i] = nums[j] * nums[k] + nums[l]`。
n ≤ 1000，|v| ≤ 10^4。例：[2,3,7,1] → True（7 = 2·3 + 1）；[5,2,1,0] → False（5 = 5·1 + 0 重复用了下标 0）。
Follow-up：返回 [i, j, k, l]，没有则 []。

## 2026-12-14 · B · 15min（新题；Zoox 列表）

- 口述：像 4Sum II，移项成 `y - b = a · x`，积和差各自双循环，hash 对上。方向对。
  - 中途想"先 sort 解决下标冲突"：sort 不能让一个元素变两个，还丢原下标；[2,3,7,1] 排序后差的下标 (3,0) 夹着积的下标 (1,2)，按位置规定顺序会漏解。
  - 收敛到：key = 积，value = list of (j,k)；查到后逐个检查四个下标互不相同。
- 手跑：是（[5,2,1,0] 纸上写了 product 和每对的差），但照想法走，没照代码走：
  1. `product[res].append` 在空 dict 上 → KeyError，纸上直接写出了 `10: [(0,1)]`。
  2. 差都不在 product 里那一对，纸上打 ✗ 跳过；代码没有跳过，`for k,l in product[prod]` 用了没赋值的 `prod` → UnboundLocalError。
- 第 2 版：改 defaultdict，`elif` 改成 `if`，但 for 仍在 if 外面 → 还是 UnboundLocalError；两个差都命中时 prod 被覆盖，只查一个 list。
- 第 3 版：for 挂进各自的 if 里 → 正确。5 个用例 + 30000 组随机（n ≤ 7，值 [-6,6]）与 permutations 暴力对拍一致。
- signal：一个等式里有四个数、两两一组 → 移项拆两边，一边建 hash（4Sum II）；单数组时 value 存下标对的 list，查到后检查下标互不相同。
- 口诀：纸上打 ✗ 跳过的地方，代码里要找到对应的 if；只在分支里有意义的循环就放进分支里，别用变量把值带出分支。
- 复杂度：时间期望 O(n²)，理论最坏 O(n³)（冲突 pair 必含 i 或 j，每次最多扫 O(n)）；空间 O(n²)。
- 改进：`for d in [diff1, diff2]` 合并两段；或第二段枚举有序对 i ≠ j 只算一个差；建表时 |积| > 2·10^4 直接跳过（差不可能那么大）。
- 数据放大（n = 10^5）：存 pair 不可行。差 ∈ [-2·10^4, 2·10^4] → 积也只需在此范围 → 枚举 a 时 x 只到 2·10^4/|a|，调和级数 O(V log V)；差那边按值 + 次数（或 FFT）；下标不重复变成次数够不够。
- 追问"啥是调和级数"：1 + 1/2 + … + 1/N ≈ ln N；同类是埃氏筛。

## 2026-12-20 · B · 15min（12-14 B 的重写；第一档）

- 口述：打字。key = 差值，value = list of (i, j)；对乘积查表，查到后检查下标互不相同。复杂度 n²；边界一开始答不出，追问后说出了"下标不重复"。
- 错：实现错。两段内层都写了 `range(1, n)`，枚举出 `i == j` 的对（如 (1,1)）和反过来的对。`[5,2,1,0]` 中 `diffs[0]` 里有 `(1,1)`，在 `k=0, l=3`（`prod = 0`）时通过了下标检查（只比较了两组之间，没检查 `i ≠ j`），返回 True。对应的是 `2 = 5·0 + 2`，下标 1 用了两次。
- 修：`range(i+1, n)`、`range(k+1, n)`。与 permutations 暴力解对拍 3 万组，结果一致。
- 手跑：是，但仍是按想法写的。纸上只列了 `i < j` 的 6 对，`diffs[0]` 写成不存在，`k=0, l=3` 写了 ✗ 跳过；代码实际在这一步 return True。
- 12-14 那次的 KeyError 和 UnboundLocalError 没再犯（改用了 defaultdict，for 也放进了 if 里面）。
- 口诀：外层写了 `range(n-1)`，内层就该从 `i+1` 开始；两层循环的范围要配套写。
- 追问：普通 dict 的写法。存之前 `if k not in d: d[k] = []`（或 `setdefault`）；查的时候用 `if prod in diffs`，defaultdict 的 `diffs[prod]` 读到不存在的 key 会插入空 list。
