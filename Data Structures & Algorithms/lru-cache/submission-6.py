class Node:
    def __init__(self, key = None):
        self.key = key
        self.nxt = None
        self.prev = None

class DLL:
    def __init__(self, capacity):
        self.capacity = capacity
        self.head = Node()
        self.tail = Node()
        self.head.nxt = self.tail
        self.tail.prev = self.head
        self.nodes = {}

    def append(self, key):
        newNode = Node(key)
        prev = self.tail.prev 

        prev.nxt = newNode
        newNode.prev = prev 

        newNode.nxt = self.tail
        self.tail.prev = newNode

        self.nodes[key] = newNode
        return
    
    def remove(self, key):
        if key not in self.nodes:
            return
        nodeToRemove = self.nodes[key]
        prev = nodeToRemove.prev
        nxt = nodeToRemove.nxt
        prev.nxt = nxt
        nxt.prev = prev
        del self.nodes[key]
        return
    
    def removeLRU(self):
        nodeToRemove = self.head.nxt
        deletedKey = nodeToRemove.key
        self.head.nxt = nodeToRemove.nxt
        nodeToRemove.nxt.prev = self.head
        del self.nodes[nodeToRemove.key]
        return deletedKey

    def length(self):
        return len(self.nodes.keys())
    
    def peekCapacity(self):
        return self.capacity

class LRUCache:

    def __init__(self, capacity: int):
        self.kvstore = {}
        self.DLL = DLL(capacity = capacity)        

    def get(self, key: int) -> int:
        if key not in self.kvstore:
            return -1
        self.DLL.remove(key)
        self.DLL.append(key)
        return self.kvstore[key]

    def put(self, key: int, value: int) -> None:
        if key in self.kvstore:
            self.kvstore[key] = value
            self.DLL.remove(key)
            self.DLL.append(key)
            return
        
        self.kvstore[key] = value
        self.DLL.append(key)
        capacity = self.DLL.peekCapacity()
        length = self.DLL.length()
        if length > capacity :
            deletedKey = self.DLL.removeLRU()
            del self.kvstore[deletedKey]
            
        return

