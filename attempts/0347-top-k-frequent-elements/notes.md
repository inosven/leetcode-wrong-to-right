# LC 347 Top K Frequent Elements

## 2026-11-17 · B · 30min

- 层级：定义错。`list_count = list(counts.values())` 是"每个数一个频次"（有重复），但遍历时每个 i 取走一整个桶 `cton[list_count[i]]`，当成了"不重复的频次"→ 同频次的桶被重复取。
- 反例：`[1,1,2,2,3]`, k=3 → `list_count=[2,2,1]`，i=0 取 [1,2]，i=1 又取 [1,2] → `[1,2,1]`，应为 `[1,2,3]`。
- 修改：`list_count = list(cton.keys())`。range(k) 不会越界：每桶 ≥1 个数，最多 k 个桶就凑满。
- 杂项：`defaultdict(int)` 和 `.get(num, 0)` 混用（重复保护）；`i = 0` 多余。
- 追问：`dict.get(key, default)` 计数写法（普通 dict）；`sorted(counts.items(), key=lambda item: item[1], reverse=True)` 返回 list of tuples（`.items()` 产生 tuple，`sorted` 永远返回 list），取 `items[i][0]`；默认升序要 `reverse=True`。
- 复杂度：对频次 sort 是 O(m log m)；真正 O(n) 桶排序是按频次下标开数组（频次 ≤ n）从大往小扫。
- 口诀：已经按 key 分好组的数据，遍历时要遍历 key，不要遍历原始元素。

## 2026-12-07 · B · 15min（二刷）

- 思路对（按频次分组，从高到低取；上次重复取同一桶的错没再犯）。实现错：`break` 只跳出最里层 for，取够 k 个后外层继续，i 变 -1 后 `i == 0` 再也不成立。反例 [1,1,1,2,2,3], k=2 → [1,2,3]（应 [1,2]）。改 `return ans`，对拍 5000 组一致。
- 手跑：跑了，没抓到。手跑遇到 break 要写下"下一行执行哪里"，走到 return 才算完。
- 口诀：break 只跳一层；嵌套循环里找够了直接 return。
- 追问：大顶堆可以，存 (-count, num)，heapify 后弹 k 次，O(m + k log m)；小顶堆只留 k 个，O(m log k)，堆空间 O(k)。桶排序（下标 = 频次）O(n) / O(n)。
- 复杂度：O(n) / O(n)（排序的是不同频次，最多约 √(2n) 种）。改进：while 和 heap 多余。
- 数据放大：各机 Counter 相加，最后取一次 top k，不能每台先取 top k。

## 2026-12-15 · A · 15min（三刷，大顶堆）

- 全对：Counter + push (-count, num)，弹 k 次。
- 手跑：是，纸上 [1,1,1,2,2,3], k=2：每行写 pop 后的 heap、num、ans，写到 i=2 时 `i < k` 不成立 → return [1,2]（12-07 漏的"break 后下一行去哪"这次补上）。
- invariant：按 -count 的小顶堆，堆顶永远是频次最高的。
- 复杂度：O(n + m log m) / O(m)（m = 不同数个数）。
- 改进：`for _ in range(k)`；先建 list 再 heapify O(m)；小顶堆留 k 个 O(m log k)；桶排序 O(n)；`most_common(k)`。
- 数据放大：各机 Counter 相加后再取一次 top k，不能各自先取 top k。
