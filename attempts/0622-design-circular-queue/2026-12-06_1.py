# LC 622 Design Circular Queue
# https://leetcode.com/problems/design-circular-queue/
# 日期: 2026-12-06 | 章节: 设计题 | 结果: B | 用时: 15min（三刷，两版）

# 第 1 版
class MyCircularQueue:

    def __init__(self, k: int):
        self.size = k
        self.count = 0
        self.front = 0
        self.rear = 0
        self.queue = [None] * k

    def enQueue(self, value: int) -> bool:
        if self.count ==self.size:
            return False
        self.rear +=1
        if self.rear>=self.size:
            self.rear = self.rear % self.size
        self.queue[self.rear] = value
        self.count +=1
        return True

    def deQueue(self) -> bool:
        if self.count == 0:
            return False
        self.front = self.rear - self.count + 1
        if self.front < 0:
            self.front  = self.size + self.front 
        self.queue[self.front] = None
        self.count -=1

        return True
    def Front(self) -> int:
        return self.front if self.front is not None else -1

    def Rear(self) -> int:
        return self.rear if self.rear is not None else -1

    def isEmpty(self) -> bool:
        return self.count ==0
    

    def isFull(self) -> bool:
        return self.count == self.size


# 第 2 版
class MyCircularQueue2:

    def __init__(self, k: int):
        self.size = k
        self.count = 0
        self.front = 0
        self.rear = 0
        self.queue = [None] * k

    def enQueue(self, value: int) -> bool:
        if self.count ==self.size:
            return False
        self.queue[self.rear] = value
        self.rear = (self.front + self.count -1) % self.size

        self.count +=1
        self.rear +=1
        return True

    def deQueue(self) -> bool:
        if self.count == 0:
            return False
        
        self.queue[self.front] = None
        self.count -=1
        self.front = (self.rear - self.count + 1)% self.size

        return True
    def Front(self) -> int:
        return self.queue[self.front] if self.queue[self.front] is not None else -1

    def Rear(self) -> int:
        return self.queue[self.rear] if self.queue[self.rear]  is not None else -1

    def isEmpty(self) -> bool:
        return self.count ==0
    

    def isFull(self) -> bool:
        return self.count == self.size
