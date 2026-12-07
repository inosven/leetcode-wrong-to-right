# LC 692 Top K Frequent Words

## 2026-12-06 · B · 10min（repo 首次记录；12-01 在别处用分桶法做过一次）

- 提交版全对（与 sorted(key=(-cnt, w)) 对拍 5000 组一致）。自评 B：记不清 heapq 的用法。
- 关键：堆元素 (-频率, 单词)，元组逐个比较 → 频率高先出、同频字典序小先出，一个元组同时满足两个排序条件。
- heapq 速查：heapify(arr) 原地 O(n)、heappush / heappop O(log n)、h[0] 看最小、heappushpop、nsmallest(k, arr)；只有最小堆（最大堆存负数）；堆就是普通 list。
- 复杂度：O(n + k log m) / O(m)（m = 不同单词数）。
- 改进：Counter 计数；size-k 最小堆 O(m log k)，但同频要淘汰字典序大的，比较方向相反，字符串不能取负 → 要自定义类重载 __lt__；按频率分桶。
- 数据放大：按单词哈希分片汇总计数（同一个词只在一台机器上），每片 top k 再合并；不能先各机器局部 top k 再合并。

## 2026-12-06 · 讲解 · 并行版（不计成绩）

- 数据放大追问：切块 → 子进程 Counter → 计数相加合并（顺序无关）→ 最后统一取 top k。不能每块先取 top k 再合并：k=1，块 1 [a a a b b]、块 2 [c c c b b]，b 全局 4 次却在两块都排第二。
- 骨架我给，Quan 填函数体（solutions/0692-top-k-frequent-words/parallel.py）。count_chunk、merge 对；8 处错：
  - split：`workers = words` 漏 len（同日 121 split 同错，老毛病）；`n` 未定义；start 不前进；`chunks[start:]` 结果没人接，最后一块没 append。
  - 总控：`executor.map` 返回生成器，`counters[0]` TypeError，要 `list(...)`（121 写对过）。
  - top_k：`(f, w)` 漏负号 → 取了频率最低的 k 个（定义错）；`heap.heappush(heap)` 应 `heapq.heappop(heap)`（list 无此方法；要弹不是推）；漏 `return ans`（老毛病）。
  - __main__ 只调用不 print。
- 修改后本地跑通，与单机 sorted 对拍 100 组（workers 1/2/3/7）一致。
- 口诀：写完一个函数扫三件事——变量都定义了吗、表达式结果有人接住吗、有 return 吗；map 出来先 list。heap 是数据，heapq 是工具箱。
- 复杂度：计数 O(n)（墙钟 ≈ O(n/w)）、合并 O(w·m)、top k O(m + k log m)；空间 O(w·m)。多机：按 hash(word) 分片，每片完整计数后各取 top k，再合并候选。
