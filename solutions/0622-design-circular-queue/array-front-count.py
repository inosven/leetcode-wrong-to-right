# LC 622 Design Circular Queue
# https://leetcode.com/problems/design-circular-queue/
# 数组 + front + count：元素连续占 front .. front+count-1（% k）；写入在 (front + count) % k，读取在 front。
# 进队只动尾，出队只动头。每个操作 O(1) / 空间 O(k)

class MyCircularQueue:

    def __init__(self, k: int):
        self.size = k
        self.q = [0] * k
        self.front = 0
        self.count = 0

    def enQueue(self, value: int) -> bool:
        if self.count == self.size:
            return False
        i = (self.front + self.count) % self.size
        self.q[i] = value
        self.count += 1
        return True

    def deQueue(self) -> bool:
        if self.count == 0:
            return False
        self.front = (self.front + 1) % self.size
        self.count -= 1
        return True

    def Front(self) -> int:
        if self.count == 0:
            return -1
        return self.q[self.front]

    def Rear(self) -> int:
        if self.count == 0:
            return -1
        return self.q[(self.front + self.count - 1) % self.size]

    def isEmpty(self) -> bool:
        return self.count == 0

    def isFull(self) -> bool:
        return self.count == self.size
