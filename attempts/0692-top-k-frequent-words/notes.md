# LC 692 Top K Frequent Words

## 2026-12-06 · B · 10min（repo 首次记录；12-01 在别处用分桶法做过一次）

- 提交版全对（与 sorted(key=(-cnt, w)) 对拍 5000 组一致）。自评 B：记不清 heapq 的用法。
- 关键：堆元素 (-频率, 单词)，元组逐个比较 → 频率高先出、同频字典序小先出，一个元组同时满足两个排序条件。
- heapq 速查：heapify(arr) 原地 O(n)、heappush / heappop O(log n)、h[0] 看最小、heappushpop、nsmallest(k, arr)；只有最小堆（最大堆存负数）；堆就是普通 list。
- 复杂度：O(n + k log m) / O(m)（m = 不同单词数）。
- 改进：Counter 计数；size-k 最小堆 O(m log k)，但同频要淘汰字典序大的，比较方向相反，字符串不能取负 → 要自定义类重载 __lt__；按频率分桶。
- 数据放大：按单词哈希分片汇总计数（同一个词只在一台机器上），每片 top k 再合并；不能先各机器局部 top k 再合并。
