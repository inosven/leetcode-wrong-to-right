# 覆盖式变体：满了挤掉最旧的（Quan 12-21 写法：满了先复用 deQueue）
class MyCircularQueue:

    def __init__(self, k: int):
        self.size = k
        self.count = 0
        self.front = 0
        self.rear = -1          # 指最后一个元素：先挪再写
        self.q = [None] * k

    def enQueue(self, value: int) -> bool:
        if self.count == self.size:
            self.deQueue()      # 挤掉队头，空出来的格子正好是 (rear + 1) % k
        self.rear = (self.rear + 1) % self.size
        self.q[self.rear] = value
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
        return self.q[self.rear]

    def isEmpty(self) -> bool:
        return self.count == 0

    def isFull(self) -> bool:
        return self.count == self.size


if __name__ == "__main__":
    q = MyCircularQueue(3)
    assert [q.enQueue(1), q.enQueue(2), q.enQueue(3), q.enQueue(4)] == [True] * 4
    assert (q.Front(), q.Rear()) == (2, 4)
    assert (q.deQueue(), q.Front(), q.Rear()) == (True, 3, 4)
    print("ok")
