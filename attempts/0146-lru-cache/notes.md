# LC 146 LRU Cache

## 2026-12-09 · C · 15min（新题，first）

- 口述：知道"像 queue 但要用链表"，其余说不出 → 讲解后按骨架写。没思路的点：为什么 queue 不行（中间元素挪到头 O(n)）、还要 dict 定位节点、为什么双向、节点里存 key、dummy head/tail。
- 追问（概念）：head/tail 是 dummy，"插到 head 后面" = 第一个真实节点；cache 是 key → Node（不是 val）；key 是调用方定的名字（URL、用户 id），不是节点编号；remove 是从链表摘下不是销毁对象，变量还指着它就不会丢。
- helper 第 1 版：remove 只改 prev.next，漏 nxt.prev（反例 head⇄A⇄B⇄tail 先删 A 再删 B，B 还挂着）；add_front 用 while 沿 prev 找 head（cur 走到 None）、`.nxt` 拼错、只接 2 根（要 4 根）。
- get/put 第 1 版：
  1. 第一个出错点：put 里 `cache[key] = value` 漏 self. 且存的是 value 不是节点。
  2. dict 先写再判容量 → 差 1：容量 2，put(1)、put(2) 就淘汰了 1，get(1) 得 -1。
  3. 没处理 key 已存在 → 同 key 两个节点。
  4. get 先 add_front 再 remove → 把刚插的新位置摘掉，节点脱链但还在 dict。
  5. `remove(...)` 漏 self.
- 最后一版：只剩 add_front 里 `node.prev = self.head.next` 应 `self.head`。最短反例（对拍找的）容量 1：put(3,3)、put(3,4)、put(1,4) → n3.prev 指 tail，remove 后 tail.prev = tail，淘汰时 pop(哨兵 key 0) KeyError。
- 改后与 OrderedDict 对拍 3000 组一致。
- 手跑：没手跑。
- signal：O(1) 按 key 查 + O(1) 维护使用顺序 → dict(key → Node) + 双向链表 + 两个哨兵。
- 口诀：dict 管查找，双链表管顺序；节点存 key，淘汰才删得掉 dict；挪节点先摘后插；插在 A、B 之间，prev 是 A、next 是 B。
- 复杂度：O(1) / O(capacity)。数据放大：多线程加锁（整把锁或分段）；分布式按 key 哈希分片，每片独立 LRU（近似全局 LRU）。

## 2026-12-10 · B · 15min（二刷）

- 结构全对：dict + 双向链表 + 哨兵、先摘后加、已存在 key 单独处理、add_at_front 4 根指针对。
- 第 1 版三类漏写：
  1. 第一个出错点：`__init__` 哨兵没互连 → 首次 put 时 head.next 是 None，AttributeError。
  2. 漏 `self.` ×3（get/put 里 `cache[key]`、淘汰 `remove(prevtail)`）。12-09 也漏过，第二次。
  3. 增删没同步 dict：新增没写 `self.cache[key] = node`，淘汰没 `self.cache.pop(prevtail.key)` → put(1,1) 后 get(1) 得 -1，且永不淘汰。正是 12-09 最后讨论的"增删两边一起改"。
- 第 2 版正确（对拍 3000 组）。
- 手跑：没手跑（"面向对象太难手跑"）。
- 口诀：哨兵建完先互连；新增、淘汰各写两行（一行链表、一行 dict）。
- 30 秒检查：搜 `cache[` / `remove(` 前有没有 `self.`；put 里"增""删"各有没有两行。

## 2026-12-13 · A（超时）· 30min（三刷；写 15 + 自己手跑纠错 15，限时 25）

- 第一次贴出：结构全对，12-10 的哨兵互连、self.、新增写 dict 都没再犯；只漏淘汰时 `self.cache.pop(to_del.key)`。
- 新流程第一次执行：我没看代码，先问"跑过了吗"；Quan 自己手跑发现漏删 dict 并补上。最终版与 OrderedDict 对拍 3000 组一致。
- 手跑：是（手跑代替运行，提交前，抓到了 bug）。
- 判 A（自己发现、自己改完再交），但 30min 超出 25 分钟限时。
- 口诀：新增、淘汰各写两行（一行链表、一行 dict）。

## 2026-12-21 · B · 15min（四刷；清单最后一题）

- 口述：打字。双向链表 + dict；dummy 的 head 和 end 先互相连起来。get 和 put 的"移到 front"、key 已存在时更新、满了删 end 前面那个，都是追问后补上的。空间说成 n（应为 O(capacity)）。没想到删 dict 要用节点里存的 key。
- 问了 Node 怎么写，以及 `self.cache[key, Node] = {}` 这个语法错（类型标注应写成 `self.cache: dict[int, Node] = {}`）。
- 运行（OOD）中修了 3 处：
  1. `self.cache[key] = self.cache.get(key, [node])` 存成了 list，报 AttributeError: 'list' has no attribute 'prev'。Quan 以为写之前要防 KeyError：写入从来不会报 KeyError，只有读才会；`defaultdict(Node)` 也不行（Node 必须传参数，而且读一次就会插入假节点）。
  2. `remove` 里写成 `node.nxt`。
  3. 淘汰时 `self.cache.pop(key, None)` pop 的是新 key，旧节点还留在 dict 里，所以 get(2) 返回 2（期望 -1）。改成先存 `old_key = self.end.prev.key`。
- 改后跟 OrderedDict 随机对拍 3000 组一致。
- 手跑：运行代替（OOD）。
- 口诀：写入 dict 不会 KeyError，只有读才会；淘汰节点时，dict 的 key 从节点里拿，所以节点要存 key。
- 改进：两个分支都有 add_at_front，可以提到外面；`pop(old_key)` 不需要默认值；结尾的 return 可以删。
- 复杂度：每个操作 O(1)，空间 O(capacity)。
- 数据放大：多线程时 get 也会改链表，所以也要加锁，或者分片；放不下一台机器就按 key 做一致性哈希。

## 2026-12-26 · B · 15min（五刷；12-21 B 的重写；限时 15 分钟；Quan 自评 A）

- 口述：否，直接贴代码。
- 结构全对：dict + 双向链表 + 两个哨兵，`remove` / `add_at_front` 指针顺序对，`put` 更新已有 key 对，所有 `self.` 都写了。
- 实现错 ×1：淘汰时 `self.cache.pop(prev_tail)` 传了 Node 对象，字典的 key 是整数 → `KeyError`（`LRUCache(2)` 第 4 步 `put(3,3)`）。改 `prev_tail.key` 后与 OrderedDict 参考对拍 3000 组一致。第一次运行不过 → 按规则记 B。
- Quan："记不清怎么删除 node"。讲了：`del d[k]` / `d.pop(k)` 只认 key；pop 括号里放的东西和 `self.cache[...] = node` 方括号里的是同一种；没有按 value 删，所以 Node 要存 key。
- 手跑：是（打字，问了才填，只填了输入 1 的前 5 步）：`put(3,3)` 后链表填成 `(1,1)(3,3)`（照代码是 3 在前）；淘汰那几行要求单独写出 pop 的参数类型，跳过了，bug 正在那一行。
- 提醒：`class Node` 写在 LRUCache 下面，而 `remove(self, node: Node)` 有类型标注，Python < 3.14 定义类时会 NameError（本地 3.14 不报）。把 Node 挪到上面。
- 口诀：字典认 key，链表认节点；从链表回字典，要带 `.key`。
- 改进 / 数据放大：抽 `move_to_front`；多线程下 get 也要加锁，按 key 分片；Redis 式近似 LRU。

## 2026-12-28 · A · 15min（限时 15；可免手跑）

- 口述：dict 存 key → 节点，双链表存使用顺序。
- 原样运行：LC 例子 `[1, -1, -1, 3, 4]` 正确；与 OrderedDict 对拍 3000 组随机操作一致。首跑全过，记 A。
- 12-26 的错（淘汰时 `pop(prev_tail)` 用了节点而不是 key）这次写对：`self.cache.pop(prev_tail.key)`。
- 小点：`Node` 定义在 `LRUCache` 后面，运行时才用到所以没问题；若在类型注解里写 `Node`，旧版本 Python 会 NameError，放前面更稳。
