# LeetCode (Python 3)

**English** | [中文](README.zh-CN.md)

- `solutions/`: a correct solution for each problem; one file per distinct approach.
- `attempts/`: every submitted version as written, including wrong ones, plus `notes.md` with the review of each attempt (in Chinese). Append-only.

Result: A = solved independently · B = right idea, but with bugs · C = no idea

| # | Problem | Topic | Attempts | History | Solution |
|---|---|---|---|---|---|
| 15 | [3Sum](https://leetcode.com/problems/3sum/) | Two Pointers | 2 | 11-17 B, 11-25 A | [sort-two-pointers](solutions/0015-3sum/sort-two-pointers.py) |
| 18 | [4Sum](https://leetcode.com/problems/4sum/) | Two Pointers | 1 | 11-17 A | [sort-two-pointers](solutions/0018-4sum/sort-two-pointers.py) |
| 19 | [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | Linked List | 2 | 11-14 A, 11-19 A | [fast-slow-pointers](solutions/0019-remove-nth-node-from-end-of-list/fast-slow-pointers.py) |
| 40 | [Combination Sum II](https://leetcode.com/problems/combination-sum-ii/) | Backtracking | 1 | 11-19 A | [backtracking](solutions/0040-combination-sum-ii/backtracking.py) |
| 42 | [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | Monotonic Stack | 4 | 11-24 B, 11-24 C, 12-02 B, 12-02 B | [monotonic-stack](solutions/0042-trapping-rain-water/monotonic-stack.py), [two-pointers](solutions/0042-trapping-rain-water/two-pointers.py) |
| 53 | [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | Dynamic Programming | 3 | 11-30 B, 12-02 B, 12-02 A | [dp](solutions/0053-maximum-subarray/dp.py), [kadane](solutions/0053-maximum-subarray/kadane.py) |
| 59 | [Spiral Matrix II](https://leetcode.com/problems/spiral-matrix-ii/) | Array | 1 | 11-17 A | [shrink-boundaries](solutions/0059-spiral-matrix-ii/shrink-boundaries.py) |
| 64 | [Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum/) | Dynamic Programming | 1 | 12-06 B | [dp-2d](solutions/0064-minimum-path-sum/dp-2d.py), [dp-1d](solutions/0064-minimum-path-sum/dp-1d.py) |
| 84 | [Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) | Monotonic Stack | 3 | 11-24 C, 12-03 B | [monotonic-stack](solutions/0084-largest-rectangle-in-histogram/monotonic-stack.py) |
| 106 | [Construct Binary Tree from Inorder and Postorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-inorder-and-postorder-traversal/) | Binary Tree | 3 | 11-17 B, 11-25 B, 11-25 B | [recursive-slicing](solutions/0106-construct-binary-tree-from-inorder-and-postorder-traversal/recursive-slicing.py), [recursive-index-range](solutions/0106-construct-binary-tree-from-inorder-and-postorder-traversal/recursive-index-range.py) |
| 121 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Dynamic Programming | 4 | 11-25 B, 12-06 B, 12-06 B (parallel), 12-07 A | [dp-state-machine](solutions/0121-best-time-to-buy-and-sell-stock/dp-state-machine.py), [greedy-min-price](solutions/0121-best-time-to-buy-and-sell-stock/greedy-min-price.py), [parallel](solutions/0121-best-time-to-buy-and-sell-stock/parallel.py), [parallel-class](solutions/0121-best-time-to-buy-and-sell-stock/parallel-class.py) |
| 131 | [Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning/) | Backtracking | 3 | 11-19 B, 11-21 B, 12-08 B | [backtracking](solutions/0131-palindrome-partitioning/backtracking.py) |
| 134 | [Gas Station](https://leetcode.com/problems/gas-station/) | Greedy | 1 | 11-19 A | [greedy](solutions/0134-gas-station/greedy.py) |
| 136 | [Single Number](https://leetcode.com/problems/single-number/) | Bit Manipulation | 2 | 11-30 C, 12-01 A | [xor](solutions/0136-single-number/xor.py) |
| 137 | [Single Number II](https://leetcode.com/problems/single-number-ii/) | Bit Manipulation | 3 | 11-30 C, 12-02 C, 12-02 B | [bit-count-mod3](solutions/0137-single-number-ii/bit-count-mod3.py) |
| 142 | [Linked List Cycle II](https://leetcode.com/problems/linked-list-cycle-ii/) | Linked List | 3 | 11-17 B, 11-23 B, 12-07 B | [floyd-fast-slow](solutions/0142-linked-list-cycle-ii/floyd-fast-slow.py) |
| 143 | [Reorder List](https://leetcode.com/problems/reorder-list/) | Linked List | 4 | 11-23 C, 11-24 A | [array-two-pointers](solutions/0143-reorder-list/array-two-pointers.py), [reverse-second-half](solutions/0143-reorder-list/reverse-second-half.py) |
| 149 | [Max Points on a Line](https://leetcode.com/problems/max-points-on-a-line/) | Hash Table | 2 | 11-30 B, 12-07 B | [anchor-slope-gcd](solutions/0149-max-points-on-a-line/anchor-slope-gcd.py) |
| 150 | [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | Stack & Queue | 2 | 11-14 B, 11-19 B | [stack](solutions/0150-evaluate-reverse-polish-notation/stack.py) |
| 151 | [Reverse Words in a String](https://leetcode.com/problems/reverse-words-in-a-string/) | String | 2 | 11-19 B, 11-21 B | [reverse-twice](solutions/0151-reverse-words-in-a-string/reverse-twice.py) |
| 206 | [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | Linked List | 2 | 11-23 B | [iterative](solutions/0206-reverse-linked-list/iterative.py), [recursive](solutions/0206-reverse-linked-list/recursive.py) |
| 209 | [Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) | Array | 1 | 11-19 A | [sliding-window](solutions/0209-minimum-size-subarray-sum/sliding-window.py) |
| 224 | [Basic Calculator](https://leetcode.com/problems/basic-calculator/) | Stack & Queue | 7 | 11-17 C, 11-19 C, 11-20 B, 12-08 A | [two-stack](solutions/0224-basic-calculator/two-stack.py), [sign-stack](solutions/0224-basic-calculator/sign-stack.py) |
| 227 | [Basic Calculator II](https://leetcode.com/problems/basic-calculator-ii/) | Stack & Queue | 5 | 11-27 B, 11-30 B, 11-30 B, 12-02 B, 12-08 B | [two-stack](solutions/0227-basic-calculator-ii/two-stack.py), [one-stack](solutions/0227-basic-calculator-ii/one-stack.py), [symbol-stack](solutions/0227-basic-calculator-ii/symbol-stack.py) |
| 236 | [Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) | Binary Tree | 2 | 11-17 B, 11-23 A | [recursive-postorder](solutions/0236-lowest-common-ancestor-of-a-binary-tree/recursive-postorder.py) |
| 260 | [Single Number III](https://leetcode.com/problems/single-number-iii/) | Bit Manipulation | 3 | 11-30 C, 12-02 B, 12-06 A | [xor-split-lowbit](solutions/0260-single-number-iii/xor-split-lowbit.py) |
| 322 | [Coin Change](https://leetcode.com/problems/coin-change/) | Dynamic Programming | 3 | 11-20 B, 12-08 B | [dp-2d](solutions/0322-coin-change/dp-2d.py), [dp-1d](solutions/0322-coin-change/dp-1d.py), [dp-rolling](solutions/0322-coin-change/dp-rolling.py) |
| 347 | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Stack & Queue | 2 | 11-17 B, 12-07 B | [count-buckets](solutions/0347-top-k-frequent-elements/count-buckets.py), [sort-by-count](solutions/0347-top-k-frequent-elements/sort-by-count.py), [max-heap](solutions/0347-top-k-frequent-elements/max-heap.py), [bucket-sort](solutions/0347-top-k-frequent-elements/bucket-sort.py) |
| 416 | [Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) | Dynamic Programming | 4 | 11-17 B, 12-06 B, 12-07 A | [dp-2d](solutions/0416-partition-equal-subset-sum/dp-2d.py), [dp-1d](solutions/0416-partition-equal-subset-sum/dp-1d.py) |
| 443 | [String Compression](https://leetcode.com/problems/string-compression/) | Two Pointers | 3 | 11-29 B, 12-01 A | [read-write-pointers](solutions/0443-string-compression/read-write-pointers.py) |
| 452 | [Minimum Number of Arrows to Burst Balloons](https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/) | Greedy | 1 | 11-19 A | [greedy-sort-by-start](solutions/0452-minimum-number-of-arrows-to-burst-balloons/greedy-sort-by-start.py) |
| 454 | [4Sum II](https://leetcode.com/problems/4sum-ii/) | Hash Table | 2 | 11-14 A, 11-19 A | [hashmap-pair-sums](solutions/0454-4sum-ii/hashmap-pair-sums.py) |
| 496 | [Next Greater Element I](https://leetcode.com/problems/next-greater-element-i/) | Monotonic Stack | 3 | 11-14 B, 11-19 B, 11-19 A | [monotonic-stack](solutions/0496-next-greater-element-i/monotonic-stack.py) |
| 503 | [Next Greater Element II](https://leetcode.com/problems/next-greater-element-ii/) | Monotonic Stack | 1 | 11-19 A | [monotonic-stack-two-pass](solutions/0503-next-greater-element-ii/monotonic-stack-two-pass.py) |
| 543 | [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) | Binary Tree | 2 | 11-25 C, 11-28 B | [postorder-depth](solutions/0543-diameter-of-binary-tree/postorder-depth.py) |
| 622 | [Design Circular Queue](https://leetcode.com/problems/design-circular-queue/) | Design | 3 | 12-03 B, 12-03 B, 12-06 B | [array-front-count](solutions/0622-design-circular-queue/array-front-count.py) |
| 692 | [Top K Frequent Words](https://leetcode.com/problems/top-k-frequent-words/) | Heap | 1 | 12-06 B | [heap-neg-freq](solutions/0692-top-k-frequent-words/heap-neg-freq.py), [parallel](solutions/0692-top-k-frequent-words/parallel.py) |
| 695 | [Max Area of Island](https://leetcode.com/problems/max-area-of-island/) | Graph | 3 | 11-19 B, 11-21 B, 12-08 A | [dfs-stack](solutions/0695-max-area-of-island/dfs-stack.py), [dfs-recursive](solutions/0695-max-area-of-island/dfs-recursive.py), [dfs-recursive-inplace](solutions/0695-max-area-of-island/dfs-recursive-inplace.py) |
| 739 | [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) | Monotonic Stack | 3 | 11-14 C, 11-21 A, 11-24 A | [monotonic-stack](solutions/0739-daily-temperatures/monotonic-stack.py), [right-to-left-jump](solutions/0739-daily-temperatures/right-to-left-jump.py) |
| 743 | [Network Delay Time](https://leetcode.com/problems/network-delay-time/) | Graph | 1 | 12-08 C | [dijkstra-heap](solutions/0743-network-delay-time/dijkstra-heap.py), [spfa](solutions/0743-network-delay-time/spfa.py), [bellman-ford](solutions/0743-network-delay-time/bellman-ford.py) |
| 772 | [Basic Calculator III](https://leetcode.com/problems/basic-calculator-iii/) (Premium) | Stack & Queue | 8 | 11-17 C, 11-19 C, 11-20 B, 11-27 B, 11-30 B, 12-02 B, 12-08 A | [two-stack](solutions/0772-basic-calculator-iii/two-stack.py) |
| 994 | [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) | Graph | 4 | 11-28 B, 12-07 B, 12-08 A | [multi-source-bfs](solutions/0994-rotting-oranges/multi-source-bfs.py) |
| 1143 | [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) | Dynamic Programming | 2 | 11-17 C, 11-19 A | [dp-2d](solutions/1143-longest-common-subsequence/dp-2d.py) |
| 1419 | [Minimum Number of Frogs Croaking](https://leetcode.com/problems/minimum-number-of-frogs-croaking/) | String | 2 | 11-29 C, 12-01 A | [prefix-counts](solutions/1419-minimum-number-of-frogs-croaking/prefix-counts.py) |
| – | [Formula Numbers](attempts/formula-numbers/notes.md) | Stack & Queue | 1 | 12-08 C | [recursion-two-stack](solutions/formula-numbers/recursion-two-stack.py) |
