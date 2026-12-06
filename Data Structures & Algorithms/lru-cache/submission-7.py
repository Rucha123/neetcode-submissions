class Node:

    def __init__(self,key,value):
        self.key=key
        self.value=value
        self.prev=None
        self.next=None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity=capacity
        self.h={}
        self.head=Node(0,0)
        self.tail=Node(-1,-1)
        self.head.next=self.tail
        self.tail.prev=self.head

    def get(self, key: int) -> int:
        if key in self.h:
            node=self.h[key]
            self.remove(node)
            self.insert(node)
            return node.value
        return -1
        
    def put(self, key: int, value: int) -> None:

        if key in self.h:
            node=self.h[key]
            self.remove(node)
            self.insert(node)
            node.value=value
        else:
            if len(self.h)>=self.capacity:
                tp=self.tail.prev
                self.remove(tp)
                del self.h[tp.key]
            node=Node(key,value)
            self.h[key]=node
            self.insert(node)

    def insert(self,node):
        node.prev=self.head
        node.next=self.head.next
        node.next.prev=node
        self.head.next=node

    def remove(self,node):
        node.prev.next=node.next
        node.next.prev=node.prev
            
           

        
