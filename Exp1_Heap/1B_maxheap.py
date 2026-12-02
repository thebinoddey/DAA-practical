
class MaxHeap:
    def __init__(self):
        self.heap = []

    def insert(self, value):
        self.heap.append(value)
        i = len(self.heap) - 1

        # Heapify Up
        while i > 0:
            parent = (i - 1) // 2

            if self.heap[i] > self.heap[parent]:
                self.heap[i], self.heap[parent] = self.heap[parent], self.heap[i]
                i = parent
            else:
                break

    def heapify(self, i):
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2
        n = len(self.heap)

        if left < n and self.heap[left] > self.heap[largest]:
            largest = left

        if right < n and self.heap[right] > self.heap[largest]:
            largest = right

        if largest != i:
            self.heap[i], self.heap[largest] = self.heap[largest], self.heap[i]
            self.heapify(largest)

    def extract_max(self):
        if not self.heap:
            print("Heap is empty")
            return

        maximum = self.heap[0]
        self.heap[0] = self.heap[-1]
        self.heap.pop()

        if self.heap:
            self.heapify(0)

        return maximum

    def display(self):
        print(self.heap)


# Main
h = MaxHeap()

h.insert(40)
h.insert(20)
h.insert(10)
h.insert(30)

print("Max Heap:")
h.display()

print("Deleted:", h.extract_max())

print("After deletion:")
h.display()

#=============================
# Outputs:
# Max Heap:
# [40, 30, 10, 20]
# Deleted: 40
# After deletion:
# [30, 20, 10]