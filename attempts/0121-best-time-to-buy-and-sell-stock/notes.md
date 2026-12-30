# LC 121 Best Time to Buy and Sell Stock

## 2026-11-25 · B · 15min（单机版，做过）

- 层级：定义错。持有状态从 `dp[i-1][0] - prices[i]` 转移 → 允许多次交易（变成 LC 122）。反例 [1,2,1,2] → 2（应为 1）；官方示例 → 7（应为 5）。
- 修改：`dp[i][1] = max(dp[i-1][1], -prices[i])`。
- 口诀：只能买一次，买入就从 0 起算；能买多次，才从昨天的利润起算。
- 复杂度：O(n) / O(n)；改进：压成两个变量 O(1)，或贪心 min_price（并行版的基础）。
- 数据放大：几亿条价格 → 分块并行，每块 (min, max, best)，按顺序合并（Zoox 内推人给的真题，下一步教）。

## 2026-11-26 · 讲解 · 并行版（第一次，不计成绩）

- 教学顺序：先写 merge（对）→ 讲 ProcessPoolExecutor.map（结果保序）、GIL（纯计算线程不加速）、函数须在模块顶层可 pickle、`__main__` 保护 → Quan 自己拼。
- 拼装版的问题：
  1. 函数嵌在 class Solution 里：`__main__` NameError，且无法 pickle。并行版是独立脚本，不是 LeetCode 提交。
  2. summarize 定义错：`high - low` 不管先后，[5,1] → 4（应 0）。块内利润 = 今天价 − 今天之前最低价；high 只给 merge 用。
  3. 切块：`wokers` 拼写；最后一块 `[start:start+res]` 丢数据，应 `[start:]`；len < workers 未处理 → `workers = min(workers, len)`。
  4. 没用进程池（顺序 for 循环）。
  5. merged 未初始化（应从 summaries[0] 开始）；返回了不存在的变量（应 merged[2]）。
- 口诀：摘要里的最高价只给合并用；块内利润必须"今天卖减今天之前的最低价"。
- 下次：隔几天脱稿重写，那次记成绩。

## 2026-12-06 · B · 5min（二刷，单机 DP）

- 状态定义和转移都对；实现错：循环里写成 `prices[0]`，应 `prices[i]` → 每天都按第 0 天价格买卖，利润恒 0。反例 [7,1,5] → 0（应 4）。修改后与暴力对拍 5000 组一致。
- 口诀：循环变量是 i，逐个核对下标：`[i-1]` 昨天、`[i]` 今天，出现常数下标要多看一眼。
- 改进：`dp[i][1]` 单调不减，直接 `return dp[n-1][1]`；压成两个变量 O(1) = min_price + best；未用的 ProcessPoolExecutor import 删掉。
- 复杂度：O(n) / O(n)。数据放大：分块 (min, max, best)，合并 best = max(左.best, 右.best, 右.max − 左.min)。

## 2026-12-06 · B · 20min（并行版，脱稿重写，计成绩）

- 逐个部件写，每步讲一次：
  - summarize：思路对（块内 best = 今天价 − 到今天为止最低价）；`for i in len(chunk)` 漏 range、少右括号、返回顺序 (hi, lo, best) 与约定 (lo, hi, best) 不一致。
  - merge 第 1 版：输入是原始 chunk、在 merge 里调 summarize（主进程重算，池白开）、只返回 best（3 块以上无法连续合并）。第 2 版：`high = min(...)` 应 max，且 `high`/`hi` 名字不一致 NameError。从左往右合并时左边结果的 hi 用不到，min 的 bug 藏住；树形合并 merge(A, merge(B,C))、A=[1],B=[9],C=[2] 暴露（得 1 应 8）。
  - split 第 1 版：右端点 `2*i*L` 应 `(i+1)*L`、不整除时块长按 workers−1 算错、最后一块 `[:-res]` 切反、n < workers 全是空块。第 2 版：`min(prices, workers)` 应 `min(len(prices), workers)`，其余对（N≤39、w≤9 全测过）。
- 拼装版（两轮）：`if __name__ = ` 应 `==`；函数放在 class 里却直接调 `split/summarize/merge`（NameError，老毛病，同 11-26 第 1 条）；第二轮加 @staticmethod 但 split 漏了、调用仍没加 `self.`/`Solution.`；`worers` 拼写（11-26 也拼错 `wokers`）；`merged = chunks[0]` 应 `summaries[0]`（块长恰为 3 时不报错、悄悄算错）。修改后与暴力对拍一致（w = 1,2,3,7）。
- LeetCode 在线环境跑 ProcessPoolExecutor 报 BrokenPipeError（沙箱不让起 resource_tracker 子进程），与代码无关：本地跑，或在线临时换 ThreadPoolExecutor 验逻辑。
- 追问：@staticmethod = 调用时不自动传 self；`self.f` 和 `Solution.f` 对静态方法是同一个函数；普通方法传给 map 是绑定方法，会把整个 self 也 pickle 过去。
- 口诀：merge 进出同格式，才能一路合下去；子进程碰数据，主进程只碰摘要。
- 复杂度：总 O(n)，墙钟约 O(n/w) + w 次 O(1) merge + 传数据开销；切块复制 O(n)。改进：顶层函数比类 + staticmethod 更直接；块长用 ceil 均衡；大数据只传下标区间/共享内存。数据放大：多机 = map(summarize) + reduce(merge)，merge 满足结合律可树形合并。

## 2026-12-07 · A · 10min（三刷，单机贪心）

- 正确。invariant：`lo` = 到今天为止最低价，`maxprofit` = 到今天为止最大利润；先更新 lo 时最坏是当天买当天卖，利润 0。
- 手跑：未说明。
- 复杂度：O(n) / O(n)（`prices[1:]` 复制了一份）。改进：直接 `for price in prices`，空间 O(1)。
- 数据放大：流式只存两个数；多机每块 (lo, hi, best) 按时间顺序合并。

## 2026-12-09 · B · 15min（并行版，脱稿重写，LC 上写无法运行）

- 思路和 merge（含跨块 `right_hi - left_lo`）都对；全是实现错，按执行顺序：
  1. `main()` 无参数却用 `prices`（NameError）。
  2. `split(prices, wokers=2)` 拼写 → unexpected keyword；`max_workers=wokers` 未定义。`wokers` 11-26 也拼错过。
  3. summary 里 `min(prices, lo)` / `max(hi, prices)` 应为 `price`（变量名混淆，老毛病）→ list 与 float 比较 TypeError。
  4. `results[0]`：`executor.map` 返回迭代器，不可下标 → 要 `list(...)`。**自评唯一真不会的点。**
  5. `return merged` 应 `merged[2]`；缺 `if __name__ == "__main__":`（macOS spawn）。
- max_workers 用 `len(price_lst)`：split 内部调小的 workers 不会传回 main。
- 修改后与暴力对拍 200 组（n 1–12，w 1–5）一致。
- 手跑：未手跑（LC 环境跑不了）；Quan 说能跑的环境下这些小错自己能看出来。
- 口诀：循环里用单数，循环外用复数；map 要包 list。
- 复杂度：总 O(n)，墙钟约 O(n/k + k)；切块 + pickle 空间 O(n)。改进：best 初值 0、空数组先 return 0、小数据不值得开进程。数据放大：10^10 分片在多机，各机原地算 (lo, hi, best) 只回传 3 个数，按分片顺序或树形 reduce。

## 2026-12-13 · B · 15min（并行版，第一档复习；Quan 自评 A）

- 没先做 3 分钟口述（第一档要求）。
- 逻辑全对（summary、merge 三项、chunking、`list(map)` 记住了）。实现错 ×3：
  1. 函数放在 class 里（无 self / staticmethod）却直接调用 → NameError。**与 12-06 拼装版同一个错。**
  2. merge 里粘进了 summary 的 `best = max(best, price - low)` → UnboundLocalError。
  3. `chunking(prices)` 少传 workers。
- 改后（函数挪到顶层）与暴力对拍 150 组一致。
- 追问：为什么必须要块内 best？时间顺序：low/high 不记先后。反例 ① 左 [1,10]、右 [0,5]，跨块只能算 5−1=4，真答案 9 在左块内；② 左 [10,1] 的 high−low=9 是时间倒流。能不能用 stack 少一个数？不能：三个数各管一种交易，stack 要回传 O(块长)；从左往右合并时 merged 的 high 可不算，但块摘要仍需三个数，树形合并需要 high。
- 手跑：是，但在提交之后才写（[3,8]→(3,8,5)，[1,5]→(1,5,4)，merge→5，正确）。
- 口诀：class 里的函数要么 self. 要么挪出去；粘过来的行删干净再交；min/max 不记顺序，best 才记顺序。

## 2026-12-17 · A · 5min（单机贪心，四刷）

- 代码全对。
- 手跑：是（打字），`[5,1]` 对；`[7,1,5]` 第 2 天 best 写成 6（7−1，时间倒流，代码先更新 low 实际是 1−1=0），最后 6 与期望 4 不符也没停下 —— 手跑结果和期望对不上必须停下查。
- invariant：low = 今天及之前最低价，price − low = 今天卖的最大利润，best 取最大。
- 改进：best 初始化 0（不交易），low = prices[0]。
- 复杂度：O(n) / O(1)。数据放大：并行版 (low, high, best) 按序合并。

## 2026-12-23 · B · 15min（并行版，第一档；限时 10 分钟；Quan 自评 A）

- 口述：是（打字），很简略：split / summary 每段 / merge；summary 存 low high best；merge 顺序不能换；O(N)。merge 细节和 split 边界说"我会，直接写"。
- 逻辑全对（split、summary 三个数、merge 三项含跨块 `righthigh - leftlow`、`merged = processed[0]`、`list(map)`）。改完与暴力对拍 3000 组一致。
- 记 B 的两个原因（各自独立）：
  1. 第一次运行不过：三个函数放在 class 里，没有 `self` 也没有 `@staticmethod`，却用 `self.split(...)` 调用 → TypeError（多传了 self）。**第三次犯（12-06、12-13）**，写之前也提醒过。Quan 的说法：网页上不能跑、看不到报错，否则能发现。
  2. 用时 15 分钟，超过限时 10 分钟。
- 不计入的：`cocurrent` 拼写、`ProcessorPoolExecutor` 类名（v1 是 `from future import ProcessorPool`、`max_work`）。Quan 认为库名不会考、可以现场问，同意不计。正确写法：`from concurrent.futures import ProcessPoolExecutor`，`ProcessPoolExecutor(max_workers=...)`。
- 手跑：是，但第一遍没照代码走：v1 的 `if workers < len(prices)`（3 < 6 成立）被填成不成立；指出后在代码里改成 `>`，输入 1 的表才和代码一致。输入 2（`[5,1]`, workers=4）和"能不能执行"表没填，我替他原样跑的。
- 边界：`prices = []` 时 workers 被压成 0 → 除零；LC 保证 n ≥ 1。
- 口诀：函数写进 class 就二选一：形参加 `self`，或头上加 `@staticmethod`。

## 2026-12-26 · B · 15min（并行版，第一档；限时 10 分钟；Quan 自评 A）

- 口述：否（直接贴代码）。
- 算法全对（summary 三个数、merge 三项含 `right_hi - left_lo`、`merged = result[0]`、`list(map)`）。最终版改 import 拼写后真进程池跑 4 组全对，算法部分与暴力对拍 20000 组一致。
- 记 B 的原因：第一次运行不过 + 超时（15 > 10）。出错点按顺序：
  1. `split` 用 `i` 当切片起点（`prices[i:i+groups_size]`），`start` 累加了却没用。**手跑自己发现并改掉**（不计）。
  2. 三个 `def` 缩进 8 格，写在 `maxProfit` 的 `return` 之后 → UnboundLocalError（`def` 是执行语句，return 后永远执行不到）。
  3. `with ProcessPoolExecutor as executor` 没加括号（拿到的是类不是对象）。
  4. 改成 4 格缩进后还在 class 里 → NameError。**"函数放哪"第四次犯（12-06、12-13、12-23）**。
- 不计入的：`process.futures` / `cocurrent` 拼写（Quan：不会考背模块名）。
- 手跑：是（打字），输入 1（`[7,1,5,3,6,4]`, workers=2）split 表、两段 summary、merge `(1,7,5)`、返回 5 全对；输入 2 和"名字此刻存在吗"两问没答，bug 2–4 正在那两问上。
- 缩进决定名字属于谁：0 格属于模块，直接 `split(...)`；4 格属于类，要 `self.split` 且有 `self` 形参；8 格属于方法，`def` 执行之后才可用。进程池要 pickle 函数，只有模块顶层的能传 → 三个函数固定放顶层。
- 好的地方：`max_workers = len(chunks)`（workers > n 时不多开进程）。
- 边界：`prices = []` → `n // 0`；macOS 调用处要 `if __name__ == "__main__":`。
- 口诀：先 def 后调用；给进程池的函数放顶层；with 后面要对象，类名加括号。

## 2026-12-28 · B · 15min（并行版；第一档；限时 10）

- 口述：三个函数分工对（split / summary 多返回 lo、hi / merge）；`def` 放顶层、不带 self，位置对。没说「自信，免手跑」，也没手跑。
- 模块名 `cocurrent` 拼错不扣分（Quan 的规则）。改成 `concurrent` 后运行：
  1. `with ProcessPoolExecutor as executor` 少括号 → `TypeError: 'type' object does not support the context manager protocol`（12-23 也错在这里）。
  2. `summary` 的 `return` 缩进进了 `for` 循环，看完第一个价格就返回；只修 1 时输出 `[0,0,0]`。
  3. `merge` 里 `right_lo, right_hi, right_best = left`，应为 `right`；修 1、2 后输出 `[6,5,1]`（期望 `[5,5,0]`）。
- 三处都修后例子全对，对拍 150 组（真进程池）一致。
- 首跑报错，并且超时（15 > 10），记 B。Quan 觉得可以算 A，但同意记 B。
- 口诀：`return` 的缩进决定看完了多少数据；左右成对的变量拆完对一眼名字。

## 2026-12-29 · B · 15min（并行版；第一档；限时 10）

- 三个函数顶层、不带 self，`ProcessPoolExecutor(...)` 有括号，`summary` 的 return 位置对，merge 三个候选对：12-23/12-28 的老错都没再出。
- 首跑报错：
  1. `def split(prices,worker)` 参数名少了 s，函数体用 `workers`；因为下面有 `workers = n`，Python 把它当局部变量 → `UnboundLocalError`（不是 NameError，容易被带偏）。
  2. `resutls` 拼错 → NameError。
- 两处改完：例子 5 / 0 / 1，对拍 100 组（真进程池）一致。
- 没手跑也没说「自信，免手跑」；首跑报错且超时（15 > 10），记 B。Quan 先问能否记 A，后同意记 B。
- 口诀：签名里的名字和函数体里的名字，交之前对一遍。

## 2026-12-30 · A（语法 1 处）· 8min（并行版；第一档；限 10）

- split / summary / merge 三个顶层函数、Executor 括号、merge 三候选全对。
- 首跑 SyntaxError：`from concurrent.futures import ProcessPoolExecutor:` 多了冒号。去掉后例子 5 / 0，对拍 100 组一致。
- 交的"手跑"：chunks 对；`summary([7,1])` 写成 (1,7,6)（照代码是 (1,7,0)），merge 全写 (1,7,6)，return 6（答案 5）。Quan 说明：没手跑，是凭记忆写的，第一档太熟、手跑没必要。
- 手跑：否。总教练 12-30 定：第一档不再强制手跑；首跑只有 1 处纯语法 / 拼写错误、不改逻辑修好且仍在时限内 → 记 A，备注「语法 1 处」。本次按新标准记 A。
- 口诀：import 后面没有冒号；手跑每格照代码那一行算。
