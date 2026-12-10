# LC 622 Design Circular Queue
# https://leetcode.com/problems/design-circular-queue/
# 日期: 2026-12-09 | 章节: 设计题 | 结果: B | 用时: 10min（四刷）
# 第 1 版原样保留（含 bug）：rear=-1（指最后一个元素）却先写再挪；enQueue 成功 return False；Front/Rear 用真值判空（值 0 返回 -1）。
# 第 2 版改为 rear=0（指下一个空位）、先写再挪、count 判空，只剩 Rear() 应读 q[(rear-1) % size]。

class MyCircularQueue:

    def __init__(self, k: int):
        self.size = k
        self.q = [None]* k
        self.front = 0
        self.rear = -1
        self.count = 0


    def enQueue(self, value: int) -> bool:
        if self.count == self.size:
            return False
        self.q[self.rear] = value
        self.rear = (self.rear+1)%self.size
        self.count += 1
        return False
    def deQueue(self) -> bool:
        if self.count == 0:
            return False
        self.q[self.front] = None
        self.front = (self.front+1)%self.size
        self.count -= 1
        return True

    def Front(self) -> int:
        return self.q[self.front] if self.q[self.front] else -1

    def Rear(self) -> int:
        return self.q[self.rear] if self.q[self.rear] else -1


    def isEmpty(self) -> bool:
        return self.count == 0

    def isFull(self) -> bool:
        return self.count == self.size
