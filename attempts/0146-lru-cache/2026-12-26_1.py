# LC 146 LRU Cache — 2026-12-26 (B, 15min; limit 15min; Quan self-graded A)
# Verbatim. First run: KeyError at self.cache.pop(prev_tail)  (Node object, dict keys are ints).
# Fix: self.cache.pop(prev_tail.key). Everything else correct.

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {} # key:Node
        self.head = Node(-1,None)
        self.tail = Node(-2,None)
        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            self.remove(node)
            self.add_at_front(node)
            return node.val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            self.remove(node)
            self.add_at_front(node)
            node.val = value
            return
        else:
            if len(self.cache)==self.capacity:
                prev_tail = self.tail.prev
                self.remove(prev_tail)
                self.cache.pop(prev_tail)
            node = Node(key,value)
            self.add_at_front(node)
            self.cache[key] = node
            return

    def add_at_front(self,node):
        after_head = self.head.next
        self.head.next = node
        node.next = after_head
        after_head.prev = node
        node.prev = self.head
        return

    def remove(self,node: Node) -> None:
        nxt = node.next
        prev = node.prev
        prev.next = nxt
        nxt.prev = prev
        return


class Node:
    def __init__(self,key,value):
        self.key = key
        self.val = value
        self.next = None
        self.prev = None
