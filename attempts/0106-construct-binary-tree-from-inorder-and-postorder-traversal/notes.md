# LC 106 Construct Binary Tree from Inorder and Postorder Traversal

## 2026-11-17 · B · 10min

- 层级：定义错 + 实现错。思路（后序末尾是根 → 中序里找根 → 切左右递归）、`left_size`、`postorder[left_size:-1]` 都对。
- Bug 1（第一个出错点）：`inorder[:mid]` 用了值 `mid` 当下标，应为 `mid_pos`（变量名混淆）。例：根 3 → `inorder[:3]` = [9,3,15]，应为 [9]。
- Bug 2（根因，定义错）：`ntoi` 存原数组的全局下标，但 `build` 收到的是切片（局部下标）。右子树 `[15,20,7]` 里 20 的全局下标 3、局部下标 1。改 `mid_pos = inorder.index(mid)`（O(n²)），或不切片改传 `[l, r]` 区间、保留 ntoi（O(n)）。
- Bug 3：无递归出口，空列表 `postorder[-1]` IndexError → `if not postorder: return None`。
- invariant：`build` 收到的两个列表是同一棵子树的两种遍历，下标从 0 开始。
- 口诀：切片用局部下标，传区间用全局下标；哈希表存的是哪种下标，就只能在那种坐标里用。

## 2026-11-25 · B · 10min

- 层级：定义错 + 实现错 ×4。**Bug 1、2 与 11-17 完全相同（复发）**。
- Bug 1（第一个出错点）：`inorder[:mid]` 用值切片，应为 `midpos`。官方示例 → RecursionError（切错后子数组不缩小）。
- Bug 2（根因，定义错）：`ntoi` 存全局下标，build 收到的是切片（局部下标）。右子树 [15,20,7] 里 20 局部 1、全局 3。改 `inorder.index(mid)`。
- Bug 3：`TreeNode()` 没放值（默认 0），改 `TreeNode(mid)`，挪到判空之后。
- Bug 4（变量名混淆）：`build(right_inorder, right_inorder)` 应为 `right_porstorder`；名字拼错（porstorder）更容易传错。
- 上次的"缺递归出口"这次没犯。
- 口诀：切片用局部下标，传区间用全局下标；哈希表存的是哪种下标，就只能在那种坐标里用。
- 复杂度：切片版 O(n²) / O(n²)。改进：传区间 + ntoi → O(n) / O(h)。

## 2026-11-25 · B · 10min（传区间版，同日第二次）

- 改成传区间 + 全局 ntoi，坐标用对了。剩实现错 ×2：
- Bug 1（第一个出错点，又是值当下标）：`size = mid - inl` 应为 `midpos - inl`。官方示例 → IndexError。
- Bug 2：右子树后序起点 `size+pol+1` 多跳一位，应为 `pol+size`（后序里左右子树紧挨着，根在末尾）。只修 Bug 1 → RecursionError。
- invariant：每层中序区间和后序区间长度相等。
- 口诀：中序里根在中间要跳过，后序里根在末尾、左右挨着不用跳；每写完一层核对两个区间长度相等。
- 提醒：值起名 root_val，避免当下标用。
- 复杂度：O(n) / O(h)（+ ntoi O(n)）。

## 2026-12-17 · B · 5min（四刷，切片版；Quan 自评 B）

- 代码全对（随机树 5000 组：重建后中序/后序一致）。前两次的值当下标、全局/局部下标混用都没再犯；四段切片长度配对。
- 手跑：是（打字），第一层 mid、mid_pos、四段切片全对；第 3 问答了变量名没写值（右子树那层 mid_pos = 1 是局部，原数组 3）。
- 追问：左闭右闭下标写法 → solutions/closed-interval-index.py（左 in [in_l, root_pos−1] / post [post_l, post_l+L−1]；右 in [root_pos+1, in_r] / post [post_l+L, post_r−1]；L = root_pos − in_l）。
- 口诀：闭区间空是 l > r、长度 r − l + 1；中序跳根后序不跳；ntoi 是全局下标，left_size 一定减 in_l。
- 复杂度：切片版 O(n²) / O(n²)；区间版 O(n) / O(n)。
- 数据放大：深树递归 n 层 → 显式栈或从后序末尾往前扫 + 栈构树。
