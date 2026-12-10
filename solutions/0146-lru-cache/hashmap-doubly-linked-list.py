# LC 146 LRU Cache — dict(key -> Node) + 双向链表（dummy head/tail）
# https://leetcode.com/problems/lru-cache/
# head 后 = 最近用的，tail 前 = 最久没用的。与 OrderedDict 对拍 3000 组一致。

class Node:
    def __init__(self, key, val):
        self.key = key          # 淘汰时用它删 dict
        self.val = val
        self.prev = None
        self.next = None


class LRUCache:

    def __init__(self, capacity: int):
        self.size = capacity
        self.cache = {}         # key -> Node
        self.head = Node(0, 0)  # dummy head
        self.tail = Node(0, 0)  # dummy tail
        self.head.next = self.tail
        self.tail.prev = self.head

    def remove(self, node):
        prev = node.prev
        nxt = node.next
        prev.next = nxt
        nxt.prev = prev

    def add_front(self, node):
        nxt = self.head.next
        node.prev = self.head   # 先接新节点
        node.next = nxt
        self.head.next = node   # 再改旧节点
        nxt.prev = node

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            self.remove(node)       # 先摘
            self.add_front(node)    # 后插
            return node.val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self.remove(node)
            self.add_front(node)
            return
        node = Node(key, value)
        if len(self.cache) == self.size:
            lru = self.tail.prev
            self.cache.pop(lru.key)
            self.remove(lru)
        self.add_front(node)
        self.cache[key] = node
