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
