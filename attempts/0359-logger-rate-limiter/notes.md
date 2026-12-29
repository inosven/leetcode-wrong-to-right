# LC 359 Logger Rate Limiter（会员题，题面由 lc教练给出）

## 2026-12-21 · B · 10min（新题；12-21 清单第 1 题，原排 12-22，提前）

- 口述：打字，和第一版代码一起交的。dict 存 message → 上次打印时间；O(1)；空间 O(不同 message 的个数)。边界没说。
- 第一版：`__init__(self, timestamp, message)` 多了参数；首次出现的分支没有 return。要求手跑后自己改掉了。
- 第二版（手跑的这版）仍有三处跑不起来：
  1. `-> bool：` 用了全角冒号，SyntaxError。
  2. 方法少了 `self`，调用时 TypeError。
  3. `if message not in self.cache`，`__init__` 里只建了 `self.latesttime`（改名改了一半），AttributeError。
- 判断条件 `timestamp - last < 10` 写对了（t=10 → False，t=11 → True）。只有返回 True 时才更新时间，写对了。
- 手跑：是，但从"查 dict"那一步开始跑的，没从 `logger.shouldPrintMessage(1, "foo")` 这一行开始，所以三处都没碰到。
- 口诀：手跑从调用那一行开始；方法定义先看 self、名字是不是 `__init__` 里建的那个、冒号是不是半角。
- Quan：太简单，有环境运行肯定做对。面试白板没有运行环境，这三处正是会被直接看出来的。
- 复杂度：O(1) / O(不同 message 的个数)。
- 改进：用了 `in` 判断就不需要 defaultdict；两个分支可以合成一个 if。
- 数据放大：deque 存最近 10 秒内成功打印的 (t, msg)，加一个 set；每次先从队首弹出 ≥ 10 秒的，内存只和 10 秒内的 message 数量有关（solutions/queue-set-bounded-memory.py，与 dict 版随机对拍 3000 组一致）。多台机器时按 hash(message) 分片。

## 2026-12-26 · B · 10min（12-21 B 的重写；限时 10 分钟；Quan 自评 A）

- 口述：否，直接贴代码。
- 逻辑全对：`timestamp - last < 10` 拒绝；只在返回 True 时更新。
- 实现错 ×1：`messages` 五处都没写 `self.` → 第一次调用 `NameError`。`__init__` 里的 `messages = {}` 只是局部变量，对象上什么都没存。12-21 也是 self / 属性名这一类。按"第一次运行全过才是 A"记 B。
- 手跑：是（打字，问了才填），六次调用的分支、返回、字典都对；`Logger()` 那行"调用后字典"空着没填，那一格正是出错点。提示过"这一行用到的名字在哪定义、另一个函数看得见吗"，没查出来。
- 我指出后加了 `self.`，示例 `[True, True, False, False, False, True]`，随机对拍 3000 组一致。
- 当天同一类错第四次（LC 121 并行、传感器同步、LC 1188、本题）：class 里的名字归属。
- 口诀：在 class 里，凡是要跨方法用的东西，写之前先打 `self.`。

## 2026-12-28 · B · 5min（限时 10；可免手跑，没说「自信，免手跑」；Quan 自评 A）

- 口述：dict `message → time`，能打印才更新。
- 错（定义错）：新消息先 `self.log[message] = timestamp` 再往下比较，diff = 0 < 10 → False。原样运行例子 `[False, False, False, False, False, True]`，期望 `[True, True, False, False, False, True]`。
- 修：新消息分支里直接 `return True`。
- invariant：`log[m]` = m 上次**打印**的时间，没打印就不能写。和口述的"能打印才更新"一致，代码违反了它。
- 首跑结果错，记 B（Quan 自评 A）。
- 模板：哈希表记"上次发生时间"做去重/限流；"窗口内最多 N 次"要换成每个 key 一个 deque 存时间戳（滑动窗口）。
- 口诀：dict 里存的值要和定义一致，没发生的事不要先写进去。
