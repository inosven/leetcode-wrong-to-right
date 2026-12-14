# LC 146 LRU Cache
# https://leetcode.com/problems/lru-cache/
# 日期: 2026-12-13 | 章节: 设计题 | 结果: A（超时） | 用时: 30min（写 15 + 自己手跑纠错 15；限时 25）
# 第一次贴出时淘汰漏了 self.cache.pop(to_del.key)；按新流程先问"跑过了吗"，Quan 自己手跑发现并补上。下面是最终提交版。

class LRUCache:

    def __init__(self, capacity: int):
        self.size = capacity
        self.cache = {} # key:node
        self.dummy_head = Node(-2,None)
        self.dummy_tail = Node(-1,None)
        self.dummy_head.next = self.dummy_tail
        self.dummy_tail.prev = self.dummy_head

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self.remove(node)
        self.add_at_front(node)
        return node.val


    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self.remove(node)
            self.add_at_front(node)
        else:
            node = Node(key,value)
            if len(self.cache) < self.size:
                self.add_at_front(node)
            else:
                to_del = self.dummy_tail.prev
                self.cache.pop(to_del.key)
                self.remove(to_del)
                self.add_at_front(node)
            self.cache[key] = node
        return

    def remove(self, node):
        prev = node.prev
        nxt = node.next
        prev.next = nxt
        nxt.prev = prev
        return

    def add_at_front(self,node):
        next_head = self.dummy_head.next
        self.dummy_head.next = node
        node.next = next_head
        next_head.prev = node
        node.prev = self.dummy_head
        return

class Node:

    def __init__(self,key,value):
        self.val = value
        self.key = key
        self.next = None
        self.prev = None
