class MemoryAllocator:
    def __init__(self, size):
        self.memory = [0] * size   # simulate memory
        self.size = size

    def allocate(self, block_size):
        for i in range(self.size - block_size + 1):
            if all(self.memory[j] == 0 for j in range(i, i + block_size)):
                for j in range(i, i + block_size):
                    self.memory[j] = 1
                print(f"Allocated block from {i} to {i + block_size - 1}")
                return i
        print("Memory allocation failed")
        return -1

    def free(self, start, block_size):
        for i in range(start, start + block_size):
            if i < self.size:
                self.memory[i] = 0
        print(f"Freed block from {start} to {start + block_size - 1}")

    def show_memory(self):
        print("Memory:", self.memory)


# Example usage
allocator = MemoryAllocator(20)

allocator.show_memory()

p1 = allocator.allocate(5)
allocator.show_memory()

p2 = allocator.allocate(3)
allocator.show_memory()

allocator.free(p1, 5)
allocator.show_memory()