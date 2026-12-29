# v1（首交）
class MyCircularQueue:

    def __init__(self, k: int):
        self.capacity = k
        self.count = 0
        self.q = [None] * k
        self.rear = -1
        self.front = 0

    def enQueue(self, value: int) -> bool:
        if self.count == self.capacity:
            self.deQueue()
        self.rear  = (self.rear+1) % self.capacity
        self.q[self.rear] = value
        return True

    def deQueue(self) -> bool:
        if self.count ==0:
            return False
        self.q[self.front] = None
        self.front = (self.front + 1)%self.capacity
        return True


    def Front(self) -> int:
        return self.q[self.front] if self.count !=0 else -1

    def Rear(self) -> int:
        return self.q[self.rear] if self.count !=0 else -1


    def isEmpty(self) -> bool:
        return self.count ==0

    def isFull(self) -> bool:
        return self.count == self.capacity


# v2（补上 count 的增减）
class MyCircularQueue:

    def __init__(self, k: int):
        self.capacity = k
        self.count = 0
        self.q = [None] * k
        self.rear = -1
        self.front = 0

    def enQueue(self, value: int) -> bool:
        if self.count == self.capacity:
            self.deQueue()
        self.rear  = (self.rear+1) % self.capacity
        self.q[self.rear] = value
        self.count+=1
        return True

    def deQueue(self) -> bool:
        if self.count ==0:
            return False
        self.q[self.front] = None
        self.front = (self.front + 1)%self.capacity
        self.count-=1

        return True


    def Front(self) -> int:
        return self.q[self.front] if self.count !=0 else -1

    def Rear(self) -> int:
        return self.q[self.rear] if self.count !=0 else -1


    def isEmpty(self) -> bool:
        return self.count ==0

    def isFull(self) -> bool:
        return self.count == self.capacity
