# LC 1188 Design Bounded Blocking Queue
# One Condition (lock + wait room). lock -> while not ok: wait -> act -> notify_all.
# O(1) per op, O(capacity) space.
import threading
from collections import deque


class BoundedBlockingQueue(object):

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.q = deque()
        self.cond = threading.Condition()

    def enqueue(self, element: int) -> None:
        with self.cond:
            while len(self.q) == self.capacity:
                self.cond.wait()
            self.q.append(element)
            self.cond.notify_all()

    def dequeue(self) -> int:
        with self.cond:
            while len(self.q) == 0:
                self.cond.wait()
            element = self.q.popleft()
            self.cond.notify_all()
            return element

    def size(self) -> int:
        with self.cond:
            return len(self.q)
