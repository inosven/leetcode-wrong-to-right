# LC 1188 Design Bounded Blocking Queue
# One lock, two Conditions: producers wait on not_full, consumers on not_empty;
# each side notifies ONE thread of the other side (no thundering herd).
import threading
from collections import deque
class BoundedBlockingQueue(object):
    def __init__(self, capacity):
        self.capacity = capacity
        self.q = deque()
        self.lock = threading.Lock()
        self.not_full = threading.Condition(self.lock)
        self.not_empty = threading.Condition(self.lock)
    def enqueue(self, element):
        with self.lock:
            while len(self.q) == self.capacity:
                self.not_full.wait()
            self.q.append(element)
            self.not_empty.notify()
    def dequeue(self):
        with self.lock:
            while len(self.q) == 0:
                self.not_empty.wait()
            element = self.q.popleft()
            self.not_full.notify()
            return element
    def size(self):
        with self.lock:
            return len(self.q)
