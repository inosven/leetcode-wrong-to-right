# LC 622 Design Circular Queue
# https://leetcode.com/problems/design-circular-queue/
# 日期: 2026-12-03 | 章节: 设计题 | 结果: B | 用时: 10min（二刷）

class MyCircularQueue:

    def __init__(self, k: int):
        self.size = k
        self.ava = k
        self.front = 0
        self.rear = 0
        self.q = [None] * k

    def enQueue(self, value: int) -> bool:
        if self.ava ==0:
            return False
        self.rear = (self.front + (self.size-self.ava))%self.size
        self.q[self.rear] = value
        return True


    def deQueue(self) -> bool:
        if self.ava==self.size:
            return False
        self.q[self.front] = None
        self.front = (self.front+1)%self.size
        return True


    def Front(self) -> int:
        if self.ava==self.size:
            return -1
        return self.q[self.front]


    def Rear(self) -> int:
        if self.ava==self.size:
            return -1
        return self.q[self.rear]

    def isEmpty(self) -> bool:
        return self.ava == self.size
    def isFull(self) -> bool:
        return self.ava == 0
