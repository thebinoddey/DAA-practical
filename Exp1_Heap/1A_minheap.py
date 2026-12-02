
class MinHeap:
    def __init__(self):
        self.heap = []

    def insert(self, value):
        self.heap.append(value)
        i = len(self.heap) - 1

        # Heapify Up
        while i > 0:
            parent = (i - 1) // 2

            if self.heap[i] < self.heap[parent]:
                self.heap[i], self.heap[parent] = self.heap[parent], self.heap[i]
                i = parent
            else:
                break

    def heapify(self, i):
        smallest = i
        left = 2 * i + 1
        right = 2 * i + 2
        n = len(self.heap)

        if left < n and self.heap[left] < self.heap[smallest]:
            smallest = left

        if right < n and self.heap[right] < self.heap[smallest]:
            smallest = right

        if smallest != i:
            self.heap[i], self.heap[smallest] = self.heap[smallest], self.heap[i]
            self.heapify(smallest)

    def extract_min(self):
        if not self.heap:
            print("Heap is empty")
            return

        minimum = self.heap[0]
        self.heap[0] = self.heap[-1]
        self.heap.pop()

        if self.heap:
            self.heapify(0)

        return minimum

    def display(self):
        print(self.heap)


# Main
h = MinHeap()

h.insert(40)
h.insert(20)
h.insert(10)
h.insert(30)

print("Min Heap:")
h.display()

print("Deleted:", h.extract_min())

print("After deletion:")
h.display()


#============================
# outputs:
# Min Heap:
# [10, 30, 20, 40]
# Deleted: 10
# After deletion:
# [20, 30, 40]