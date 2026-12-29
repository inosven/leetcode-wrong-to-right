class MyCircularQueue:

    def __init__(self, k: int):
        self.capacity = k
        self.count = 0
        self.rear = -1
        self.front = 0
        self.q = [None] * k
    def enQueue(self, value: int) -> bool:
        if self.count ==  self.capacity:
            self.deQueue()
        self.rear = (1 + self.rear) % self.capacity
        self.q[self.rear] = value
        self.count += 1
        return True


    def deQueue(self) -> bool:
        if self.count ==  0:
            return False
        self.q[self.front] = None
        self.front = (self.front + 1) % self.capacity
        self.count -=1
        return True


    def Front(self) -> int:
        if self.count ==  0:
            return -1
        return self.q[self.front]

    def Rear(self) -> int:
        if self.count ==  0:
            return -1
        return self.q[self.rear]


    def isEmpty(self) -> bool:
        return self.count ==  0

    def isFull(self) -> bool:
        return self.count ==  self.capacity
