class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}  # key -> node
        
        # Dummy head and tail
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        
        self.head.next = self.tail
        self.tail.prev = self.head

    # Remove node from list
    def _remove(self, node):
        prev_node = node.prev
        next_node = node.next
        
        prev_node.next = next_node
        next_node.prev = prev_node

    # Insert node at end (most recent)
    def _insert(self, node):
        prev_node = self.tail.prev
        prev_node.next = node
        node.prev = prev_node
        
        node.next = self.tail
        self.tail.prev = node

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            
            # Move to most recent
            self._remove(node)
            self._insert(node)
            
            return node.value
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self._remove(self.cache[key])
        
        node = Node(key, value)
        self.cache[key] = node
        self._insert(node)

        if len(self.cache) > self.capacity:
            # Remove least recent (head.next)
            lru = self.head.next
            self._remove(lru)
            del self.cache[lru.key]

if __name__ == "__main__":
    lru = LRUCache(2)

    lru.put(1, 10)
    lru.put(2, 20)

    print("Get 1:", lru.get(1))  # Should print 10

    lru.put(3, 30)  # Removes key 2

    print("Get 2:", lru.get(2))  # Should print -1
    print("Get 3:", lru.get(3))  # Should print 30