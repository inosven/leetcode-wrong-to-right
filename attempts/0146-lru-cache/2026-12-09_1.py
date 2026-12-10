# LC 146 LRU Cache
# https://leetcode.com/problems/lru-cache/
# 日期: 2026-12-09 | 章节: 设计题 | 结果: C | 用时: 15min（新题，first；听讲解后按骨架写）
# 最后一版原样保留（含 bug）：add_front 里 node.prev = self.head.next 应为 self.head。
# 更早几版的 bug 见 notes.md。

class LRUCache:

    def __init__(self, capacity: int):
        self.size = capacity
        self.cache = {}
        self.head = Node(0,None)
        self.tail = Node(0,None)
        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            self.remove(node)
            self.add_front(node)
            return node.val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self.remove(node)
            self.add_front(node)
            return
        node = Node(key,value)
        if len(self.cache) < self.size:
            self.add_front(node)
        elif len(self.cache) == self.size:
            pretail = self.tail.prev
            self.cache.pop(pretail.key)
            self.remove(pretail)
            self.add_front(node)
        self.cache[key] = node

        return

    def remove(self, node):
        prev = node.prev
        nxt = node.next
        prev.next = nxt
        nxt.prev = prev
        return
    def add_front(self, node):
        nxt = self.head.next
        node.prev = self.head.next
        node.next = nxt
        self.head.next = node
        nxt.prev = node
        return


class Node:

    def __init__(self,key,val):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None
