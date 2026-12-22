# 第一版（count 没维护；满了 return False）
class MyCircularQueue:

    def __init__(self, k: int):
        self.size = k
        self.count = 0
        self.front = 0
        self.rear = -1
        self.q = [None] * k 

    def enQueue(self, value: int) -> bool:
        if self.count == self.size:
            return False
        self.rear +=1
        self.rear  = self.rear%self.size
        self.q[self.rear] = value
        return True

    def deQueue(self) -> bool:
        if self.count == 0:
            return False
        self.q[self.front] = None
        self.front +=1
        self.front  = self.front%self.size
        return True
    def Front(self) -> int:
        if self.count ==0:
            return -1
        return self.q[self.front]

    def Rear(self) -> int:
        if self.count ==0:
            return -1
        return self.q[self.rear]

    def isEmpty(self) -> bool:
        return self.count==0:

    def isFull(self) -> bool:
        return self.count==self.size

# 第二版：补 count（原题版本，正确）
# 第三版：覆盖式，enQueue 满了分支改成
#     def enQueue(self, value: int) -> bool:
#         if self.count == self.size:
#             self.deQueue()
#         ...（其余同第二版）
