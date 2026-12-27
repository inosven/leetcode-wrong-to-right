# LC 1188 Design Bounded Blocking Queue — 2026-12-26 (B, 15min; limit 20min)
# Two versions, both verbatim. Between them I gave the Condition API (4 facts)
# and a table of 7 things to fix; v2 fixed 3 of them.
# v2 first run: NameError deque (no import) -> NameError q -> RuntimeError
# "cannot notify on un-acquired lock" (append / notify_all outside the with block).

# ---------------- v1 (verbatim; "我记不清怎么用thread了") ----------------
# class BoundedBlockingQueue(object):
#
#     def __init__(self, capacity: int):
#         self.capacity = capacity
#         self.q = deque()
#     def enqueue(self, element: int) -> None:
#         while len(self.q) == self.capacity:
#             wait()
#         q.append(element)
#         notify_all()
#         return
#
#     def dequeue(self) -> int:
#         while len(self.q) == 0:
#             wait()
#         q.popleft()
#         notify_all()
#         return
#
#     def size(self) -> int:
#         return len(self.q)

# ---------------- v2 (verbatim) ----------------
import threading
class BoundedBlockingQueue(object):

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.q = deque()
        self.cond = threading.Condition()
    def enqueue(self, element: int) -> None:
        with self.cond:
            while len(self.q) == self.capacity:
                self.cond.wait()
        q.append(element)
        self.cond.notify_all()
        return 

    def dequeue(self) -> int:
        with self.cond:
            while len(self.q) == 0:
                wait()
        q.popleft()
        self.cond.notify_all()
        return

    def size(self) -> int:
        return len(self.q)
