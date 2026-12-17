# Overwrite variant (full -> drop oldest), not LC 622 original. 2026-12-16, B, 15min.

# v1
class MyCircularQueue:

    def __init__(self, k: int):
        self.q = [None] * k
        self.size = k
        self.front = 0
        self.rear = -1
        self.count = 0


    def enQueue(self, value: int) -> bool:
        if self.count < self.size:
            self.q[self.rear] = value
            self.count+=1
        elif self.count == self.size:
            self.front = (self.front+ 1)%self.size
            self.q[self.rear] = value
            self.rear = (self.rear+1)%self.size
        return True

    def deQueue(self) -> bool:
        if self.count ==0:
            return False
        self.q[self.front] = None
        self.front = (self.front+ 1)%self.size
        self.count-=1
        return True

    def Front(self) -> int:
        return  self.q[self.front] if self.q[self.front]!=None else -1


    def Rear(self) -> int:
        return  self.q[self.rear] if self.q[self.rear]!=None else -1

    def isEmpty(self) -> bool:
        if self.count ==0:
            return True
        return False


    def isFull(self) -> bool:
        if self.count == self.size:
            return True
        return False

# v2: enQueue only
    def enQueue(self, value: int) -> bool:
        if self.count < self.size:
            self.rear = (self.rear+1)%self.size
            self.q[self.rear] = value

            self.count+=1
        elif self.count == self.size:
            self.front = (self.front+ 1)%self.size
            self.rear = (self.rear+1)%self.size
            self.q[self.rear] = value
        return True
