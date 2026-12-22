# LeetCode (Python 3)

[English](README.md) | **中文**

- `solutions/`：每题对的版本，方法不同各存一份。
- `attempts/`：每次提交的原样代码（含错版）+ `notes.md` 讲解记录，只增不改。

结果：A 独立做出 · B 思路对但有 bug · C 没思路

| # | 题目 | 章节 | 次数 | 结果记录 | 解法 |
|---|---|---|---|---|---|
| 15 | [3Sum](https://leetcode.com/problems/3sum/) | 双指针 | 2 | 11-17 B, 11-25 A | [sort-two-pointers](solutions/0015-3sum/sort-two-pointers.py) |
| 18 | [4Sum](https://leetcode.com/problems/4sum/) | 双指针 | 1 | 11-17 A | [sort-two-pointers](solutions/0018-4sum/sort-two-pointers.py) |
| 19 | [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | 链表 | 2 | 11-14 A, 11-19 A | [fast-slow-pointers](solutions/0019-remove-nth-node-from-end-of-list/fast-slow-pointers.py) |
| 40 | [Combination Sum II](https://leetcode.com/problems/combination-sum-ii/) | 回溯 | 1 | 11-19 A | [backtracking](solutions/0040-combination-sum-ii/backtracking.py) |
| 42 | [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | 单调栈 | 4 | 11-24 B, 11-24 C, 12-02 B, 12-02 B | [monotonic-stack](solutions/0042-trapping-rain-water/monotonic-stack.py), [two-pointers](solutions/0042-trapping-rain-water/two-pointers.py) |
| 53 | [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | 动态规划 | 3 | 11-30 B, 12-02 B, 12-02 A | [dp](solutions/0053-maximum-subarray/dp.py), [kadane](solutions/0053-maximum-subarray/kadane.py) |
| 56 | [Merge Intervals](https://leetcode.com/problems/merge-intervals/) | 贪心 | 2 | 12-13 B, 12-16 A | [sort-sweep](solutions/0056-merge-intervals/sort-sweep.py) |
| 59 | [Spiral Matrix II](https://leetcode.com/problems/spiral-matrix-ii/) | 数组 | 1 | 11-17 A | [shrink-boundaries](solutions/0059-spiral-matrix-ii/shrink-boundaries.py) |
| 64 | [Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum/) | 动态规划 | 2 | 12-06 B, 12-14 A | [dp-2d](solutions/0064-minimum-path-sum/dp-2d.py), [dp-1d](solutions/0064-minimum-path-sum/dp-1d.py) |
| 84 | [Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) | 单调栈 | 3 | 11-24 C, 12-03 B | [monotonic-stack](solutions/0084-largest-rectangle-in-histogram/monotonic-stack.py) |
| 106 | [Construct Binary Tree from Inorder and Postorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-inorder-and-postorder-traversal/) | 二叉树 | 4 | 11-17 B, 11-25 B, 11-25 B, 12-17 B | [recursive-slicing](solutions/0106-construct-binary-tree-from-inorder-and-postorder-traversal/recursive-slicing.py), [recursive-index-range](solutions/0106-construct-binary-tree-from-inorder-and-postorder-traversal/recursive-index-range.py), [closed-interval-index](solutions/0106-construct-binary-tree-from-inorder-and-postorder-traversal/closed-interval-index.py) |
| 120 | [Triangle](https://leetcode.com/problems/triangle/) | 动态规划 | 1 | 12-17 B | [dp-2d-top-down](solutions/0120-triangle/dp-2d-top-down.py), [dp-1d-bottom-up](solutions/0120-triangle/dp-1d-bottom-up.py) |
| 121 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | 动态规划 | 5 | 11-25 B, 12-06 B, 12-06 B（并行）, 12-07 A, 12-17 A | [dp-state-machine](solutions/0121-best-time-to-buy-and-sell-stock/dp-state-machine.py), [greedy-min-price](solutions/0121-best-time-to-buy-and-sell-stock/greedy-min-price.py), [parallel](solutions/0121-best-time-to-buy-and-sell-stock/parallel.py), [parallel-class](solutions/0121-best-time-to-buy-and-sell-stock/parallel-class.py) |
| 131 | [Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning/) | 回溯 | 4 | 11-19 B, 11-21 B, 12-08 B, 12-15 A | [backtracking](solutions/0131-palindrome-partitioning/backtracking.py) |
| 134 | [Gas Station](https://leetcode.com/problems/gas-station/) | 贪心 | 1 | 11-19 A | [greedy](solutions/0134-gas-station/greedy.py) |
| 136 | [Single Number](https://leetcode.com/problems/single-number/) | 位运算 | 2 | 11-30 C, 12-01 A | [xor](solutions/0136-single-number/xor.py) |
| 137 | [Single Number II](https://leetcode.com/problems/single-number-ii/) | 位运算 | 4 | 11-30 C, 12-02 C, 12-02 B, 12-15 B | [bit-count-mod3](solutions/0137-single-number-ii/bit-count-mod3.py) |
| 142 | [Linked List Cycle II](https://leetcode.com/problems/linked-list-cycle-ii/) | 链表 | 3 | 11-17 B, 11-23 B, 12-07 B | [floyd-fast-slow](solutions/0142-linked-list-cycle-ii/floyd-fast-slow.py) |
| 143 | [Reorder List](https://leetcode.com/problems/reorder-list/) | 链表 | 4 | 11-23 C, 11-24 A | [array-two-pointers](solutions/0143-reorder-list/array-two-pointers.py), [reverse-second-half](solutions/0143-reorder-list/reverse-second-half.py) |
| 146 | [LRU Cache](https://leetcode.com/problems/lru-cache/) | 设计题 | 3 | 12-09 C, 12-10 B, 12-13 A(30min) | [hashmap-doubly-linked-list](solutions/0146-lru-cache/hashmap-doubly-linked-list.py) |
| 149 | [Max Points on a Line](https://leetcode.com/problems/max-points-on-a-line/) | 哈希表 | 3 | 11-30 B, 12-07 B, 12-14 B | [anchor-slope-gcd](solutions/0149-max-points-on-a-line/anchor-slope-gcd.py), [anchor-slope-pruned](solutions/0149-max-points-on-a-line/anchor-slope-pruned.py) |
| 150 | [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | 栈与队列 | 3 | 11-14 B, 11-19 B, 12-09 B | [stack](solutions/0150-evaluate-reverse-polish-notation/stack.py) |
| 151 | [Reverse Words in a String](https://leetcode.com/problems/reverse-words-in-a-string/) | 字符串 | 3 | 11-19 B, 11-21 B, 12-15 A | [reverse-twice](solutions/0151-reverse-words-in-a-string/reverse-twice.py) |
| 206 | [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | 链表 | 4 | 11-23 B, 12-09 B, 12-14 A | [iterative](solutions/0206-reverse-linked-list/iterative.py), [recursive](solutions/0206-reverse-linked-list/recursive.py) |
| 209 | [Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) | 数组 | 1 | 11-19 A | [sliding-window](solutions/0209-minimum-size-subarray-sum/sliding-window.py) |
| 224 | [Basic Calculator](https://leetcode.com/problems/basic-calculator/) | 栈与队列 | 8 | 11-17 C, 11-19 C, 11-20 B, 12-08 A, 12-14 B | [two-stack](solutions/0224-basic-calculator/two-stack.py), [sign-stack](solutions/0224-basic-calculator/sign-stack.py) |
| 227 | [Basic Calculator II](https://leetcode.com/problems/basic-calculator-ii/) | 栈与队列 | 7 | 11-27 B, 11-30 B, 11-30 B, 12-02 B, 12-08 B, 12-14 B, 12-20 A | [two-stack](solutions/0227-basic-calculator-ii/two-stack.py), [one-stack](solutions/0227-basic-calculator-ii/one-stack.py), [symbol-stack](solutions/0227-basic-calculator-ii/symbol-stack.py) |
| 236 | [Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) | 二叉树 | 2 | 11-17 B, 11-23 A | [recursive-postorder](solutions/0236-lowest-common-ancestor-of-a-binary-tree/recursive-postorder.py) |
| 260 | [Single Number III](https://leetcode.com/problems/single-number-iii/) | 位运算 | 4 | 11-30 C, 12-02 B, 12-06 A, 12-15 A | [xor-split-lowbit](solutions/0260-single-number-iii/xor-split-lowbit.py) |
| 274 | [H-Index](https://leetcode.com/problems/h-index/) | 排序 | 1 | 12-17 A | [sort-shrink](solutions/0274-h-index/sort-shrink.py), [counting](solutions/0274-h-index/counting.py) |
| 322 | [Coin Change](https://leetcode.com/problems/coin-change/) | 动态规划 | 4 | 11-20 B, 12-08 B, 12-14 B | [dp-2d](solutions/0322-coin-change/dp-2d.py), [dp-1d](solutions/0322-coin-change/dp-1d.py), [dp-rolling](solutions/0322-coin-change/dp-rolling.py) |
| 347 | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | 栈与队列 | 3 | 11-17 B, 12-07 B, 12-15 A | [count-buckets](solutions/0347-top-k-frequent-elements/count-buckets.py), [sort-by-count](solutions/0347-top-k-frequent-elements/sort-by-count.py), [max-heap](solutions/0347-top-k-frequent-elements/max-heap.py), [bucket-sort](solutions/0347-top-k-frequent-elements/bucket-sort.py) |
| 359 | [Logger Rate Limiter](https://leetcode.com/problems/logger-rate-limiter/) | 哈希表 | 1 | 12-21 B | [hashmap](solutions/0359-logger-rate-limiter/hashmap.py), [queue-set-bounded-memory](solutions/0359-logger-rate-limiter/queue-set-bounded-memory.py) |
| 416 | [Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) | 动态规划 | 4 | 11-17 B, 12-06 B, 12-07 A | [dp-2d](solutions/0416-partition-equal-subset-sum/dp-2d.py), [dp-1d](solutions/0416-partition-equal-subset-sum/dp-1d.py) |
| 443 | [String Compression](https://leetcode.com/problems/string-compression/) | 双指针 | 3 | 11-29 B, 12-01 A | [read-write-pointers](solutions/0443-string-compression/read-write-pointers.py) |
| 452 | [Minimum Number of Arrows to Burst Balloons](https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/) | 贪心 | 1 | 11-19 A | [greedy-sort-by-start](solutions/0452-minimum-number-of-arrows-to-burst-balloons/greedy-sort-by-start.py) |
| 454 | [4Sum II](https://leetcode.com/problems/4sum-ii/) | 哈希表 | 3 | 11-14 A, 11-19 A, 12-09 B | [hashmap-pair-sums](solutions/0454-4sum-ii/hashmap-pair-sums.py) |
| 496 | [Next Greater Element I](https://leetcode.com/problems/next-greater-element-i/) | 单调栈 | 3 | 11-14 B, 11-19 B, 11-19 A | [monotonic-stack](solutions/0496-next-greater-element-i/monotonic-stack.py) |
| 503 | [Next Greater Element II](https://leetcode.com/problems/next-greater-element-ii/) | 单调栈 | 1 | 11-19 A | [monotonic-stack-two-pass](solutions/0503-next-greater-element-ii/monotonic-stack-two-pass.py) |
| 543 | [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) | 二叉树 | 2 | 11-25 C, 11-28 B | [postorder-depth](solutions/0543-diameter-of-binary-tree/postorder-depth.py) |
| 622 | [Design Circular Queue](https://leetcode.com/problems/design-circular-queue/) | 设计题 | 5 | 12-03 B, 12-03 B, 12-06 B, 12-09 B, 12-16 B（覆盖式） | [array-front-count](solutions/0622-design-circular-queue/array-front-count.py) |
| 692 | [Top K Frequent Words](https://leetcode.com/problems/top-k-frequent-words/) | 堆 | 1 | 12-06 B | [heap-neg-freq](solutions/0692-top-k-frequent-words/heap-neg-freq.py), [parallel](solutions/0692-top-k-frequent-words/parallel.py) |
| 695 | [Max Area of Island](https://leetcode.com/problems/max-area-of-island/) | 图论 | 4 | 11-19 B, 11-21 B, 12-08 A, 12-15 B | [dfs-stack](solutions/0695-max-area-of-island/dfs-stack.py), [dfs-recursive](solutions/0695-max-area-of-island/dfs-recursive.py), [dfs-recursive-inplace](solutions/0695-max-area-of-island/dfs-recursive-inplace.py) |
| 739 | [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) | 单调栈 | 3 | 11-14 C, 11-21 A, 11-24 A | [monotonic-stack](solutions/0739-daily-temperatures/monotonic-stack.py), [right-to-left-jump](solutions/0739-daily-temperatures/right-to-left-jump.py) |
| 743 | [Network Delay Time](https://leetcode.com/problems/network-delay-time/) | 图论 | 3 | 12-08 C · 12-09 B · 12-13 B | [dijkstra-heap](solutions/0743-network-delay-time/dijkstra-heap.py), [spfa](solutions/0743-network-delay-time/spfa.py), [bellman-ford](solutions/0743-network-delay-time/bellman-ford.py) |
| 772 | [Basic Calculator III](https://leetcode.com/problems/basic-calculator-iii/) (Premium) | 栈与队列 | 9 | 11-17 C, 11-19 C, 11-20 B, 11-27 B, 11-30 B, 12-02 B, 12-08 A, 12-14 B | [two-stack](solutions/0772-basic-calculator-iii/two-stack.py) |
| 931 | [Minimum Falling Path Sum](https://leetcode.com/problems/minimum-falling-path-sum/) | 动态规划 | 1 | 12-20 B | [rolling-1d](solutions/0931-minimum-falling-path-sum/rolling-1d.py), [in-place](solutions/0931-minimum-falling-path-sum/in-place.py) |
| 994 | [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) | 图论 | 4 | 11-28 B, 12-07 B, 12-08 A | [multi-source-bfs](solutions/0994-rotting-oranges/multi-source-bfs.py) |
| 1049 | [Last Stone Weight II](https://leetcode.com/problems/last-stone-weight-ii/) | 动态规划 | 2 | 12-15 C, 12-16 A | [knapsack-1d](solutions/1049-last-stone-weight-ii/knapsack-1d.py) |
| 1143 | [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) | 动态规划 | 2 | 11-17 C, 11-19 A | [dp-2d](solutions/1143-longest-common-subsequence/dp-2d.py) |
| 1419 | [Minimum Number of Frogs Croaking](https://leetcode.com/problems/minimum-number-of-frogs-croaking/) | 字符串 | 3 | 11-29 C, 12-01 A, 12-15 A | [prefix-counts](solutions/1419-minimum-number-of-frogs-croaking/prefix-counts.py) |
| 1631 | [Path With Minimum Effort](https://leetcode.com/problems/path-with-minimum-effort/) | 图论 | 4 | 12-09 B, 12-13 B, 12-14 B, 12-16 B | [dijkstra-minimax](solutions/1631-path-with-minimum-effort/dijkstra-minimax.py), [prim](solutions/1631-path-with-minimum-effort/prim.py) |
| – | [Formula Numbers](attempts/formula-numbers/notes.md) | 栈与队列 | 3 | 12-08 C · 12-09 B · 12-13 B | [recursion-two-stack](solutions/formula-numbers/recursion-two-stack.py) |
| – | [Ice Cream Truck](attempts/ice-cream-truck/notes.md) | 图论 | 1 | 12-16 C | [bfs-earliest-arrival](solutions/ice-cream-truck/bfs-earliest-arrival.py) |
| – | [Linear Four Numbers](attempts/linear-four-numbers/notes.md) | 哈希表 | 3 | 12-14 B, 12-20 B, 12-21 A | [hashmap-pair-products](solutions/linear-four-numbers/hashmap-pair-products.py), [plain-dict](solutions/linear-four-numbers/plain-dict.py) |
| – | [Nickname Grouping](attempts/nickname-grouping/notes.md) | 贪心 | 3 | 12-15 C, 12-16 B, 12-20 B | [counts-deal](solutions/nickname-grouping/counts-deal.py), [heap-most-first](solutions/nickname-grouping/heap-most-first.py) |
| – | [Kinematics](attempts/kinematics/notes.md) | 数学 | 1 | 12-20 B | [three-functions](solutions/kinematics/three-functions.py), [rear-end-simulation](solutions/kinematics/rear-end-simulation.py) |
