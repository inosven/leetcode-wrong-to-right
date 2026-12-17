# Nickname Grouping（昵称分组，非 LeetCode 题，Zoox onsite tier 1）

题目：n 个人各有昵称 `nicknames[i]`（可重复），分成每组正好 k 人，同组内不能有重复昵称。返回任意一种方案，不能分返回 `[]`。保证 `n % k == 0`，n ≤ 10^5。
例：`["al","bo","al","cy","bo","di"], k=3` → `[["al","bo","cy"],["al","bo","di"]]`；`["al","al","al","bo"], k=2` → `[]`。
追问：n % k != 0 允许最后一组不满；昵称流式进来、内存装不下。

## 2026-12-15 · C · 30min（新题；Zoox tier 1）

- 口述：跳过了，直接贴代码；被要求后补：无解条件对（`max_count > n // k`，鸽巢）；构造"按 count 排序，每个 key 拿一次"；复杂度说 n。
- v1：
  1. `ans = [[] * n_counts]` → `[[]]`，长度 1（可变对象初始化老毛病）。
  2. `if j == k: break` 在 `for j in range(k)` 里永远不触发；最内层循环 append 后不停，一组塞进所有 key。
  3. 按 count 升序：`["a","a","b","c"], k=2` → 第 1 组拿 b,c，第 2 组 a,a 冲突（有解 [a,b],[a,c]）。
  4. 复杂度实际 `groups × k × d = n·d`，不是 n。
- v2：加 taken 计数，每组扫 dict 一遍。`[[] * groups]` 仍是 `[[]]` → i=1 IndexError；修好后 `["b","c","a","a"]` → [b,c] 和 [a]，组不满（每轮从 dict 开头扫，小户先被拿光）。
- 手跑：是（打字报结果），但照想法走：报 `ans = [[], []]`（实际 `[[]]`），`["b","c","a","a"]` 报 `[[b,a],[a,c]]`（实际第 1 组拿 b,c）。没抓到 bug。
- Quan 提"sort 一次后每组从多的开始拿"：反例 `["a","a","b","b","c","c"], k=2`，固定顺序 → [a,b],[a,b],[c]；必须是"当前"最多的。
- v3（发牌法）：`i` 未初始化、内层 while 有 `i > 0` 进不去且外层死循环、`ans[...] = nickname` 覆盖而不是 append。Quan 要答案。
- v4（看答案后）：`ans[i%g]` 但变量叫 `ans_size` → NameError（变量名混淆）。
- 参考：counts 直接发牌 O(n)（solutions/counts-deal.py）；heap 每组拿当前最多的 k 个 O(n log d)（solutions/heap-most-first.py）。两者 20000 组随机对拍通过。
- 追问 heappop 为什么不会一直 pop 同一个：pop 后放 `taken`，整组拿完才 push 回，同组不可能再拿到；剩 r 组时人数 r·k、每名 ≤ r，所以至少 k 种名字可 pop。
- signal：分组 + 同组不能重复 + 某元素最多 g 次 → 同名连续排好，按 `i % g` 发牌；或每组拿当前剩余最多的 k 个（heap）。
- 口诀：同名不同组 → 排好轮流发；`i` 是全局发牌位置，放两层循环外。
- 复杂度：发牌 O(n) 时间、O(d) 额外空间；按名字 sort 再发 O(n log n)；heap O(n log d) 但常数大（Python 层 pop/push）。
- 改进：面试写 counts 发牌版；heap 版留给组大小不同或要动态"先给最多的"的变体。
- 数据放大：两遍流——第一遍统计 counts（O(d) 内存），第二遍按 counts 顺序输出、用全局下标 `i % g` 定组直接写出；分布式先 map-reduce 汇总 counts，再按名字给每台机器分全局下标起点。
- 追问 1（n % k != 0）：g = ceil(n/k)，条件 max_count > g，发牌不变（不满的组分散，各差一人）；要"只有最后一组不满"需换构造。

## 2026-12-16 · B · 15min（复习第 1 次，排序发牌）

- 实现错：`counts[name] += counts.get(name,0) + 1` → `+=` 先读 `counts[name]`，空 dict 第一轮 KeyError。改 `=`。
- 修完其余全对：排序后 `ans[i % n_group].append(names[i])`；昨天的 `[[]*g]`、i 未初始化、变量名对不上都没再犯。
- 手跑：是（打字 `["b","a","b"], k=1`），但第一行写了心里的 b:1，没照 `+=` 实际执行 → 没抓到。
- 口述：写完后才补（又跳过了写前口述）。无解条件对；"为什么同名不同组"只说做法没说理由（同名连续、长度 ≤ g、连续 g 个下标 mod g 两两不同）；复杂度 O(n log n) 对。
- 不排序 O(n) 版忘了：遍历 counts，每个名字连续发 counts[name] 次，i 放两层循环外。
- 口诀：`+=` 会先读一次，key 不在就 KeyError；用 .get 计数写 `=`。
