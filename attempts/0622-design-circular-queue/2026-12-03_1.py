# LC 622 Design Circular Queue
# https://leetcode.com/problems/design-circular-queue/
# 日期: 2026-12-03 | 章节: 设计题 | 结果: B | 用时: 15min（第一次做）

# 第一版
class MyCircularQueue:

    def __init__(self, k: int):
        self.size = k
        self.q = [None] * k
        self.avai = k
        self.front = 0
        self.rear = 0

    def enQueue(self, value: int) -> bool:
        if self.avai > 0:
            if self.avai == self.size:
                self.front = 0
            for i in range(self.size):
                if self.q[i] == None:
                    self.q[i]=value
                    self.rear = i
                    self.avai -=1
                    return True
        else:
            return False

    def deQueue(self) -> bool:
        if self.avai == self.size:
            return False
        self.q[self.front] = None
        self.front+=1
        if self.front >=self.size:
            self.front = 0
        self.avai+=1
        return True
    def Front(self) -> int:
        if self.avai == self.size:
            return -1
        else:
            return self.front 

    def Rear(self) -> int:
        if self.avai == self.size:
            return -1
        else:
            return self.rear


    def isEmpty(self) -> bool:
        return self.avai == self.size
    def isFull(self) -> bool:
        return self.avai == 0


# 第二版（写入位置改成 (front + count) % k，Front/Rear 返回值；enQueue 成功分支漏 return True）
class MyCircularQueue2:

    def __init__(self, k: int):
        self.size = k
        self.q = [None] * k
        self.avai = k
        self.front = 0
        self.rear = 0

    def enQueue(self, value: int) -> bool:
        if self.avai > 0:
            i = (self.front + (self.size-self.avai)) % self.size
            self.q[i] =value
            self.rear =i
            self.avai -=1
        else:
            return False

    def deQueue(self) -> bool:
        if self.avai == self.size:
            return False
        self.q[self.front] = None
        self.front+=1
        if self.front >=self.size:
            self.front = 0
        self.avai+=1
        return True
    def Front(self) -> int:
        if self.avai == self.size:
            return -1
        else:
            return self.q[self.front]

    def Rear(self) -> int:
        if self.avai == self.size:
            return -1
        else:
            return self.q[self.rear]


    def isEmpty(self) -> bool:
        return self.avai == self.size
    def isFull(self) -> bool:
        return self.avai == 0
