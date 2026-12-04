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
