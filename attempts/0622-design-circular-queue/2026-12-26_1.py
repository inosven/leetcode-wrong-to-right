# LC 622 Design Circular Queue, overwrite variant — 2026-12-26 (B, 15min; limit 10min; Quan self-graded A)
# Verbatim. "自信，免手跑" (said after pasting): run as pasted, first run fails:
# deQueue() on an empty queue returns -1, expected False. Everything else correct.

class MyCircularQueue:

    def __init__(self, k: int):
        self.capacity = k
        self.count = 0
        self.head = 0
        self.rear = -1
        self.q = [None] * k
    def enQueue(self, value: int) -> bool:
        if self.count == self.capacity:
            self.deQueue()
        self.rear = (self.rear+1)%self.capacity
        self.q[self.rear] = value
        self.count+=1
        return True


    def deQueue(self) -> bool:
        if self.count == 0:
            return -1
        self.q[self.head] = None
        self.head +=1
        self.head = self.head % self.capacity
        self.count-=1
        return True


    def Front(self) -> int:
        if self.count == 0:
            return -1
        return self.q[self.head]

    def Rear(self) -> int:
        if self.count == 0:
            return -1
        return self.q[self.rear]


    def isEmpty(self) -> bool:
        return self.count == 0

    def isFull(self) -> bool:
        return self.count == self.capacity
