# LC 622 Design Circular Queue

## 2026-12-03 · B · 15min（第一次做，Zoox 真题"环形缓冲区"）

- 口述阶段问清：满了 enQueue 返回 False（不覆盖；覆盖式 ring buffer 是另一种设计，面试先问）；环形仍要分 front / 尾；空队列 deQueue 返回 False。
- 第一版：
  - ①（第一个出错点，实现错）：Front/Rear 返回下标不是值。
  - ②（定义错）：enQueue 从 0 找第一个空格写入。空格分在数组两头时错：k=4，enQ 1,2,3 → deQ → enQ 4 写到 0 号格，front 走到 3 号格读到 None。应写在 (front + count) % k。
- 第二版：enQueue 成功分支漏 `return True`（返回 None）。老毛病同类：有的分支漏 return。
- 口诀：头在 front，尾后一格是 (front + count) % k；进队只动尾，出队只动头。
- 复杂度：每个操作 O(1)（原版 enQueue 扫描 O(k)）/ O(k)。改进：avai → count；rear 可算出；is None。
- 数据放大：多线程生产者-消费者加锁/条件变量（queue.Queue(maxsize=k)）；单生产单消费可无锁（front/rear 各归一方，留一格空位区分空满）。

## 2026-12-03 · B · 10min（二刷，同日）

- 写入位置 (front + 已用格数) % k 已改对；实现错：`ava`（空位数）只读不写，enQueue 漏 `ava -= 1`，deQueue 漏 `ava += 1` → 队列永远"空"：Front/Rear 恒 -1，每次 enQueue 都覆盖 front 格，永不满。反例 k=3：enQueue(1) → Front() 得 -1。
- invariant：元素数 = size − ava，占 front 起连续格；rear 和空/满/Front/Rear 都由 ava 推出，所以每次成功进出队都要同步 ava。修改后与 deque 随机对拍 3000 组一致。
- 口诀：状态变量定义了就要维护，谁改结构谁更新计数。
- 改进：ava → count；rear 不存，Rear() 算 (front + count − 1) % size；置 None 非必需。复杂度 O(1) / O(k)。
- 数据放大：多生产者/消费者加锁或 queue.Queue(maxsize=k)；单生产单消费无锁需留一格空位区分空满。

## 2026-12-06 · B · 15min（三刷，两版）

- 设计：rear = 最后一个元素位置 + count，队头由 (rear − count + 1) % size 推出。
- 第 1 版：
  - ①（老毛病，同 12-03 第一版①）：Front/Rear 返回下标不是值；`int is not None` 恒真，空队列返回不了 -1。
  - ②（定义错）：rear 初始 0 却表示"最后一个元素的位置"，先 +1 再写 → 第一个元素落在 1 号格，front 还指 0；self.front 只在 deQueue 算一次，且指向刚删的格（存了不更新）。改：rear 初始 -1（或 k−1），Front 现算 (rear − count + 1) % size，空判断用 count。
- 第 2 版：enQueue 先写 queue[rear] 再算 rear = (front + count − 1) % size 再 +1（+1 在 % 外）→ k=3：enQueue(1) 后 rear=3，enQueue(2) IndexError。改：先 rear = (front + count) % size，再写入，删 rear += 1。deQueue 的 (rear − count + 1) 公式正确。修改后与 deque 对拍 3000 组一致。
- 追问：rear 也能 (rear+1)%size？能，但 rear 初始须 -1 / k−1。"先写再挪"也行，但 rear 变成"下一个空位"，初始 0，Rear() 要读 (rear − 1) % size（只改 enQueue 时 Rear 读到 None 返回 -1）。
- 口诀：先定 rear 指哪儿，再推三件事：初始值、进队顺序、Rear() 读哪格；要么存要么算，别存了不更新。
- 复杂度：O(1) / O(k)。改进：进队只动尾、出队只动头，各自 +1 取模；或只存 front + count。数据放大：并发时"算位置 + 写入 + count+1"要原子（加锁）。

## 2026-12-09 · B · 10min（四刷，两版）

- 第 1 版：
  - ①（第一个出错点，定义错，同 12-06 追问）：`rear = -1`（最后一个元素）却"先写再挪"（下一个空位）。k=3 enQueue(1) 写进 q[-1] 即 2 号格，Front() 读 q[0] 得 -1。负下标不报错，藏得深。
  - ② enQueue 成功分支 `return False`（12-03 第二版也是成功分支返回值出错）。
  - ③ Front/Rear 用 `if self.q[...]` 判空，值 0 返回 -1 → 用 count。
- 第 2 版：改成 rear = 下一个空位（初始 0、先写再挪、count 判空），只剩 `Rear()` 读 `q[rear]`（是空位）→ 应 `q[(rear - 1) % size]`。k=3 enQueue(1) 后 Rear() 得 None。
- 两种定义改后都与 deque 对拍 3000 组（含值 0）一致。
- 手跑：没手跑。
- 对照：rear 指最后一个元素 → 初始 -1、先挪再写、读 q[rear]；rear 指下一个空位 → 初始 0、先写再挪、读 q[(rear-1)%size]。
- 口诀：先定 rear 指哪儿，再推三件事；rear 是空位，就读它前一格；判空满看 count 不看格子。
- 复杂度：O(1) / O(k)。改进：rear 不存，Rear() 现算 (front + count - 1) % size；deQueue 置 None 非必需。数据放大：并发时"挪 rear + 写 + count+1"要原子，或 queue.Queue(maxsize=k)。

## 2026-12-16 · B · 15min（覆盖式变体：满了挤掉最旧的）

- 先问：满了加元素 front 怎么变？—— 622 原题拒绝（return False，都不动）；覆盖式 front 被 rear 推着走一格。
- v1 定义错：rear 含义不一致。初始化 `rear = -1`（指最后一个元素），未满分支没挪 rear 一直写 `q[-1]`；满分支先写再挪（"指下一个空位"的写法，会覆盖最新元素而不是最旧的）。运行输出：加 1,2,3 后 `[None, None, 3]`，Front=-1。
- v2：两个分支都先挪再写 → 正确（加 4 后 [4,2,3]，Front 2、Rear 4；deQueue 后 3/4）。
- 运行：是（OOD，贴了三行 print 输出）。
- Quan 问"622 原题为啥不能覆盖，题里没写"：看返回值（"return true if successful" → 能失败，只能是满）和例子（enQueue(4) → false，Rear 仍 3）。面试先问拒绝还是覆盖。
- 口诀：rear 指"最后一个"就先挪再写（初值 -1），指"空位"就先写再挪（初值 0）；选一种贯彻所有分支。
- 改进：elif → else；挪 rear + 写入提到 if 外；Front/Rear 用 isEmpty() 判空，不靠 `!= None`。
- 复杂度：O(1) / O(k)。数据放大：多线程加锁；单生产者单消费者可无锁（front 只消费者改、rear 只生产者改）。

## 2026-12-21 · B · 15min（覆盖式变体二刷）

- 口述：跳过，说"答案里都有"。
- 第一版：
  1. 实现错，老毛病：`count` 只读不写，enQueue 和 deQueue 都没更新，跟 12-03 二刷的 `ava` 一模一样。运行结果：`True True True True / -1 -1 / False -1 -1`。
  2. 满了写成 `return False`，那是原题的做法，不是覆盖式。
  - 另有 `return self.count==0:` 多一个冒号。
  - Quan 一开始把输出解释成"满了不允许再加"，这个解释不对：第 4 个 enQueue 返回了 True，说明满了的判断根本没触发。
- 第二版：补上 count，变成原题版本，跟 deque 对拍 3000 组一致。
- 第三版：满了的分支改成 `self.deQueue()`，复用出队，然后照常进队。输出 `2 4 / True 3 4`，跟 `deque(maxlen=k)` 对拍 3000 组一致（含 k=1）。这比我给的"手动挪 front、count 减 1"更好。
- 运行：是（OOD）。
- 口诀：状态变量定义了就要维护，谁改结构谁更新计数；变体只改差异的那一步，能复用已经写对的方法就复用。
- 改进：deQueue 里置 None 不是必需的。
- 复杂度：O(1) / O(k)。
- 数据放大：多线程时"满了先 deQueue 再写"必须在同一把锁里；覆盖式下生产者也会改 front，单生产单消费的无锁前提不成立。

## 2026-12-26 · B · 15min（覆盖式变体三刷；限时 10 分钟；Quan 自评 A）

- 口述：否，直接贴代码。
- 我问手跑时说「自信，免手跑」（贴完代码之后说的）；原样运行第一次不过 → 不是 A；另外 15 > 限时 10。
- 实现错 ×1：空队列 `deQueue()` 返回 `-1`，签名是 `-> bool`，应 `False`（`-1` 还是真值）。照 `Front` / `Rear` 的 guard 抄的。Quan 引了题面 Rear 那句（空返回 -1）；答：那句说的是 Rear，deQueue 是 boolean。
- 其余全对：`head / rear / count`，`rear = -1` 起步先加再写；覆盖 = 满了先 `self.deQueue()` 再正常入队，三个变量都由已有代码维护。改 `False` 后与 deque 参考对拍 5000 组（k 1–4，含覆盖）一致。
- invariant：队列 = 从 head 起连续 count 格（绕圈），rear 是最后一格下标。
- 口诀：写 return 前看一眼签名箭头后面的类型。
- 改进：rear 可由 `(head + count - 1) % k` 算出。数据放大：ring buffer；SPSC 可无锁，覆盖式下生产者也动 head 需加锁。

## 2026-12-28 · B · 15min（覆盖式变体；限时 10；要手跑）

- 口述：先说"enQueue 只动 rear、dequeue 只动 front"，指出满时要挤掉队头后改为"满了就 deQueue 再 enQueue"。变量含义没单独说。
- 交代码后问"跑过了吗"，Quan 没跑，直接问下一题；我替他跑：`k=2` 的 9 步输出 `[True, True, True, -1, -1, False, False, False, -1]`，期望 `[True, True, True, 2, 3, True, True, False, -1]`。
- 错（实现错）：`count` 只读不写，enQueue 漏 `+= 1`、deQueue 漏 `-= 1`，队列永远"空"。和 12-03 的 `ava` 只读不写同一类。
- v2 补上后 9 步对，与 deque 对拍 5000 组随机操作一致。
- 首跑错、超时（15 > 10）、没手跑，记 B。
- 口诀：计数器只读不写等于没有；每个 `if self.count ...` 都去找对应的 `+=` / `-=`。

## 2026-12-29 · A · 10min（覆盖式变体；限时 10；要手跑）

- 变量：front 指队头，rear 指最后一个元素（初始 -1），count 计数。满了先 `self.deQueue()` 再走正常 enQueue。
- 手跑（纸上）：k=2，enQueue 1/2/3，照代码走，第 3 步 `q = [3, 2]`，front=1，rear=0，count=2，对。
- 首跑全过：9 步 `[True, True, True, 2, 3, True, True, False, -1]`，与 deque 对拍 5000 组一致。12-28 漏的 count `+=` / `-=` 这次都在。
- 首次 A（第一次覆盖式变体全过）。
- 改进：rear 可现算 `(front + count - 1) % capacity`。
- 口诀：满了先腾位，再走正常路。
