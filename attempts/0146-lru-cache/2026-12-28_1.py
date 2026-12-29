class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.head = Node(-1,None)
        self.tail = Node(-2,None)
        self.head.next =  self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self.remove(node)
        self.add_at_head(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self.remove(node)
            self.add_at_head(node)
        else:
            if len(self.cache) == self.capacity:
                prev_tail = self.tail.prev
                self.remove(prev_tail)
                self.cache.pop(prev_tail.key)
            node = Node(key,value)
            self.cache[key] = node
            self.add_at_head(node)
        return 

    def remove(self, node):
        nxt = node.next
        prev = node.prev
        prev.next = nxt
        nxt.prev = prev
        return

    def add_at_head(self,node):
        after_head = self.head.next
        self.head.next = node
        node.next = after_head
        after_head.prev = node
        node.prev = self.head
        return

class Node:

    def __init__(self, key, value):
        self.key = key
        self.val = value
        self.next = None
        self.prev = None
