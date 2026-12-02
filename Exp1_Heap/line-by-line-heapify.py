
class MinHeap:
    def __init__(self):  #Constructor
        self.heap = []

    def insert(self, value): #Adds the new element at the end of the heap
        self.heap.append(value)
        i = len(self.heap) - 1 #Stores the index of the newly inserted element.

        # Heapify Up
        while i > 0:
            parent = (i - 1) // 2 #Calculates the index of the parent node.
            
            #Checks whether the child is smaller than the parent. If yes, the min heap property is violated.
            
            if self.heap[i] < self.heap[parent]:
                self.heap[i], self.heap[parent] = self.heap[parent], self.heap[i]
                #Swaps the parent and child values to restore the min heap property.
                i = parent
            else:
                break

    def heapify(self, i):
        # Initially assumes the current node is the smallest and calculates the indices of its children.
        smallest = i
        left = 2 * i + 1
        right = 2 * i + 2
        n = len(self.heap)

        #Checks whether the left child exists and is smaller.
        if left < n and self.heap[left] < self.heap[smallest]:
            smallest = left

        #Checks whether the right child exists and is smaller.
        if right < n and self.heap[right] < self.heap[smallest]:
            smallest = right
        
        #Checks whether the smallest element is different from the current root.
        if smallest != i:
            self.heap[i], self.heap[smallest] = self.heap[smallest], self.heap[i]
            self.heapify(smallest) #Swaps the elements and recursively restores the heap property in the affected subtree.

    def extract_min(self):
        if not self.heap:
            print("Heap is empty")
            return

        minimum = self.heap[0] #Stores the root element, which is the minimum.
        self.heap[0] = self.heap[-1]
        self.heap.pop() #Replaces the root with the last element and removes the last position.

        if self.heap:
            self.heapify(0) #Restores the min heap property starting from the root.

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