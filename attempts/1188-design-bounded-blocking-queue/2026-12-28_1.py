# v1（首交；开头粘贴带进来的 twoSum 两行已去掉）
from concurrent.future import threading
class BoundedBlockingQueue:

    def __init__(self,capacity):
        self.cond = threading.Condition()
        self.capacity = capacity
        self.q = deque()


    def enqueue(self,element):
        with self.cond:
            while self.size == self.capacity:
                self.cond.wait()
            self.append(element)
            self.cond.nofity_all()
        return

    def dequeue(self):
        with self.cond:
            while self.size == 0:
                self.cond.wait()
            self.q.popleft()
            self.cond.nofity_all()
        return

    @property
    def size(self):       
        with self.cond:
            return len(self.q)


# v2
import threading
class BoundedBlockingQueue:

    def __init__(self,capacity):
        self.cond = threading.Condition()
        self.capacity = capacity
        self.q = deque()


    def enqueue(self,element):
        with self.cond:
            while self.size() == self.capacity:
                self.cond.wait()
            self.q.append(element)
            self.cond.notify_all()
        return

    def dequeue(self):
        with self.cond:
            while self.size() == 0:
                self.cond.wait()
            val = self.q.popleft()
            self.cond.notify_all()
        return val

    def size(self):       
        with self.cond:
            return len(self.q)
