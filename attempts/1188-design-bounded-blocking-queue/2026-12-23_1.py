# LC 1188 Design Bounded Blocking Queue — 2026-12-23 attempt 1 (C, 15min)

# ---------- v1: before seeing the answer (single-threaded idea; does not run) ----------
# class BoundedBlockingQueue(object):
#
#     def __init__(self, capacity: int):
#         self.capacity = capacity
#         self.size = 0
#         self.q = deque()
#
#     def enqueue(self, element: int) -> None:
#         if len(self.q) < self.capacity:
#             self.q.append(element)
#             self.size +=1
#
#         else:
#             await
#
#     def dequeue(self) -> int:
#         if len(self.q) >0:
#             self.q.popleft()
#             self.size -=1
#
#     def size(self) -> int:
#         return self.size

# ---------- v2: written after studying the answer (first run: len(q) should be len(self.q)) ----------
class BoundedBlockingQueue(object):

    def __init__(self, capacity: int):
        self.capacity =capacity
        self.q = deque()
        self.cond = Condition()

    def enqueue(self, element: int) -> None:
        with self.cond:
            while len(q) == self.capacity:
                self.cond.wait()
            self.q.append(element)
            self.cond.notify_all()

    def dequeue(self) -> int:
        with self.cond:
            while len(q)==0:
                self.cond.wait()
            element = self.q.popleft()
            self.cond.notify_all()
            return element

    def size(self) -> int:
        with self.cond:
            return len(self.q)
