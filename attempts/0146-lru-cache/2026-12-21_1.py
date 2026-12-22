# 最终版（第一次运行前：cache 存成 [node]、remove 里 node.nxt、淘汰时 pop(key) 而不是被淘汰节点的 key）
class LRUCache:

    def __init__(self, capacity: int):
        self.size = capacity
        self.cache = {} # key->Node
        self.head = Node(-1,None)
        self.end = Node(-2,None)
        self.head.next = self.end 
        self.end.prev = self.head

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
            if len(self.cache) == self.size:
                old_key = self.end.prev.key
                self.remove(self.end.prev)
                self.cache.pop(old_key,None)
            node = Node(key,value)
            self.add_at_front(node)
            self.cache[key] = node
        return



    def add_at_front(self,node):
        afterhead = self.head.next
        self.head.next = node
        node.next = afterhead
        afterhead.prev = node
        node.prev = self.head
        return


    def remove(self,node:Node) -> None:
        prev = node.prev
        nxt = node.next
        prev.next = nxt
        nxt.prev = prev
        return


class Node:

    def __init__(self,key,value):
        self.key = key
        self.val = value
        self.next = None
        self.prev = None
