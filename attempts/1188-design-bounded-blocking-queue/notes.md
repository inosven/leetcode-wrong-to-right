# LC 1188 Design Bounded Blocking Queue（会员题，并发）

题意（转述）：实现线程安全的有界阻塞队列。`enqueue` 满了阻塞到有空位；`dequeue` 空了阻塞到有元素；`size()` 返回当前个数。多个生产者线程只 enqueue、多个消费者线程只 dequeue。不能用自带的阻塞队列。

## 2026-12-23 · C · 15min（新题）

- 口述：打字。存储答 stack（应为 deque，FIFO）；互斥没懂（问"只有一个调用方吗，还是要 lock"）；等待答 `await`（那是 asyncio，不是线程）；"醒来要再检查"答对。
- v1（看答案前）：单线程写法。`await` 单独一行是语法错；`self.size` 和 `def size` 重名；满了走 else 元素丢了（等不是分支，是前置条件）；dequeue 没 return、空了没等；没有锁。
- Quan 说没写过多线程，要答案学。讲了 `threading.Condition`（一把锁 + 等待室；`wait` = 放锁、睡、醒后重新拿锁）、`while` 不是 `if`、`Condition(lock)` 共用一把锁分两个等待室。
- v2（照答案重写）：第一次运行 `len(q)` 漏 `self.`（两处），改后通过（4 生产者 4 消费者、容量 1–3、300 轮无死锁、不丢不重）。Quan 没法在 LC 跑（无会员），我原样替他跑的。
- signal：多线程同时调用 + 条件不满足要阻塞 → `Condition`：拿锁 → `while` 不行就 `wait` → 做事 → `notify_all`。
- 口诀：等不是分支，是前置条件。一把锁管互斥，等待室按"等什么"分；在自己的等待室等，去对方的等待室叫人。
- 复杂度：每次操作 O(1)（不算等待），空间 O(capacity)。
- 改进：一把锁两个 Condition（not_full / not_empty），各 `notify()` 一个，避免惊群（solutions/two-conditions.py）。单 Condition 版不能用 `notify()`，会叫错人全体卡死。
- 数据放大：线程多 → 两个条件变量 + notify；更高吞吐 → 环形数组 + 头尾两把锁；跨机器 → 消息队列 + 背压。

## 2026-12-26 · B · 15min（12-23 C 后第 1 天；限时 20 分钟；Quan 自评 B）

- 口述：是（打字）：用 while，做完通知所有等待的。while 的理由说成"要一直检查有没有锁"；纠正：重新检查的是条件（满/空），被叫醒到拿回锁之间别人可能抢走空位/元素；`wait()` 返回时锁已自动拿回。没说用什么同步工具。
- v1：骨架对（`while 条件: wait` → 动作 → `notify_all`），但 API 全忘："我记不清怎么用thread了"。没有 Condition、没有 with，`wait()` / `notify_all()` 当全局函数写。
- 我给了 Condition 的 4 个事实和 7 处待补的表，没给拼好的代码。追问"锁是哪个"：Condition() 内部自带一把锁，`with self.cond` 就是拿它；`Condition(self.lock)` 是自己传一把。
- v2 补了 `self.cond`、`with self.cond:`、enqueue 的 `self.cond.wait()`。剩下的（我给了最小修改）：
  1. 没 `from collections import deque`。
  2. **动作和 notify 掉到 with 外面（缩进）** → `RuntimeError: cannot notify on un-acquired lock`；即使不报错，检查和 append 之间放了锁，两个生产者都看到"不满"会超容量。
  3. `q.append` / `q.popleft` 没 `self.`（12-23 同一个错：`len(q)`）。
  4. dequeue 里 `wait()` 没 `self.cond.`；`popleft()` 的值丢了，返回 None。
  5. `size` 没持锁。
- 运行：Quan 没跑；我跑的最小修改版，4 生产者 4 消费者，容量 1/2/3 各 200 轮，`[0..19] 0`，无死锁。
- 口诀：with 里面三件事，查、做、叫，一件都不能掉出来。判断一行在不在 with 里：它碰了 self.q，或者是 wait/notify 吗。
- 改进 / 数据放大：两个 Condition 共用一把锁 + `notify()`；头尾各一把锁；跨机器用消息队列 + 背压。

## 2026-12-28 · B · 10min（限时 20；可免手跑，没说「自信，免手跑」）

- 口述：一句话「notify_all 和 wait」。
- Condition 用法全对（with 拿锁、while 重查、wait、notify_all 都在同一个 with 里）。
- 首交四处实现错，按运行顺序：`self.append(element)` 应为 `self.q.append`（AttributeError）；`nofity_all` 拼错（AttributeError）；`dequeue` 的 `popleft()` 结果没 return；`@property def size` 让 LC 的 `queue.size()` 变成调用 int（TypeError）。`from concurrent.future import threading` 应为 `import threading`，模块名不扣分。
- 追问为什么去掉 `@property`：property 让 `queue.size` 直接得到值，`queue.size()` 就是调用 int；LC 按题目调用 `size()`，接口由题目定。
- `Condition()` 默认是 RLock，所以 with 里再调 `self.size()`（又 with 一次）不会死锁。
- v2 全修好；4 生产 4 消费、容量 1/2/3 测试全部到齐、无死锁。
- 首跑报错，记 B。
- 口诀：容器操作写 `self.q.xxx`；dequeue 取出的值要 return；题目怎么调就怎么定义。
