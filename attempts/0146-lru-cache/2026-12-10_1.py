# LC 146 LRU Cache
# https://leetcode.com/problems/lru-cache/
# 日期: 2026-12-10 | 章节: 设计题 | 结果: B | 用时: 15min（二刷）
# 第 1 版 bug：__init__ 哨兵没互连；get/put/淘汰处漏 self.（3 处）；新增没写 dict、淘汰没删 dict。
# 下面是改后提交版（正确，与 OrderedDict 对拍 3000 组一致）。

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.head = Node(0,None)
        self.tail = Node(0,None)
        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            self.remove(node)
            self.add_at_front(node)
            return node.val
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self.remove(node)
            self.add_at_front(node)
            return
        node = Node(key,value)
        if len(self.cache) < self.capacity:
            self.add_at_front(node)
        elif len(self.cache) == self.capacity:
            prevtail = self.tail.prev
            self.cache.pop(prevtail.key)
            self.remove(prevtail)
            self.add_at_front(node)
        self.cache[node.key] = node
        return

    def remove(self,node):
        prev = node.prev
        nxt = node.next
        prev.next = nxt
        nxt.prev = prev
        return


    def add_at_front(self,node):
        afterhead = self.head.next
        self.head.next = node
        node.prev = self.head
        node.next = afterhead
        afterhead.prev = node
        return

class Node:

    def __init__(self, key, value):
        self.val = value
        self.key = key
        self.next = None
        self.prev = None
