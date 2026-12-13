# LC 622 复盘（2026-12-13，4 次 B）

| 日期 | 卡在哪 |
|---|---|
| 12-03 ① | Front/Rear 返回下标不是值；写入位置从 0 扫空格 |
| 12-03 ② | 空位计数 `ava` 只读不写；enQueue 成功漏 `return True` |
| 12-06 | Front/Rear 返回下标、`is not None` 判空；**rear 定义不一致**（初始 0 却当"最后一个元素"）；front 存了不更新；第 2 版 +1 在 % 外 |
| 12-09 | **rear 定义不一致**（-1 却先写再挪）；成功 `return False`；用格子真值判空（值 0）；第 2 版换成空位定义后 Rear() 读错格 |

## 规律
- **rear 定义不一致：3 次**（12-06、12-09 两版）。核心问题。
- **Front/Rear 的返回和判空：3 次**（返回下标、`is not None`、用值的真假）。
- **enQueue 成功分支的返回值：2 次**。
- 根因：同时存了 front、rear、count 三个状态，每次都要手工保持一致，哪个没跟上就错。

## 重写方案
**只存 front + count，不存 rear**：
- 写入位置 = `(front + count) % k`
- Rear() 读 `q[(front + count - 1) % k]`
- 空 / 满只看 count，返回值写成 True / False 两支

少一个变量，就少一个"定义不一致"的机会。

## 验证（新规则：OOD 题停表前实际运行一次）
k=3：enQ 1,2,3 → enQ 4 得 False → Rear 得 3 → deQ → enQ **0** → Rear 得 **0**（值 0）→ Front 得 2 → isFull 得 True。
覆盖：绕回、满、值为 0。
