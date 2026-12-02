# Theory

- A Heap is a special tree-based data structure that satisfies two important properties:
1. It must be a Complete Binary Tree.
2. It must follow the Heap Property (Heap Order Property).

- There are 2 types of heap: min heap and max heap

- **Min Heap :** It is a Complete Binary Tree in which the value of every parent node is smaller than or equal to its child nodes.
- **Max Heap :** It is a Complete Binary Tree in which the value of every parent node is greater than or equal to its child nodes.

![Min  & Max Heap](https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRKYCDe0NSDpjMXjAB2Gq18sNOsSkzS_xJJ_13MSCMIAw&s=10)

------

### Formulas
- Parent = (i-1)/2
- Left child = 2*i+1
- Right Child = 2*i+2

For example, if the current node is at index 1:
- Parent = index 0
- Left child = index 3
- Right child = index 4

------

### HEapify
Heapify is the process of rearranging elements to maintain the heap property.

There are two important operations:
- Heapify Up
- Heapify Down

#### HEapify Up
Used during insertion.
Steps:
1. Insert the new element at the end of the array.
2. Compare it with its parent.
3. If the heap property is violated, swap them.
4. Continue moving upward until the heap property is satisfied.

#### Heapify Down
Used during deletion.
Steps:
1. Replace the root with the last element.
2. Compare the root with its children.
3. Find the smallest child in Min Heap or largest child in Max Heap.
4. Swap if necessary.
5. Continue downward until the heap property is restored.

------

### Program explanation (python)
This program includes four main functions:
- insert()
- heapify()
- extract_min()
- display()

------

## VIVA
1. **What is a heap?**
A heap is a complete binary tree that satisfies the heap-order property.

2. **What is the difference between Min Heap and Max Heap?**
In Min Heap, the smallest element is at the root, whereas in Max Heap, the largest element is at the root.

3. **What is heapify?**
Heapify is the process of restoring the heap property by comparing a node with its children and swapping when necessary.

4. **Why do we use an array to implement a heap?**
Because a heap is a complete binary tree, it can be stored efficiently in an array without requiring pointers.

5. **What is the time complexity of insertion?**
O(log n), because an element may move from the leaf level to the root level.

6. **What is the time complexity of heapify?**
O(log n), because it may traverse the height of the tree.

7. **What is the difference between heapify up and heapify down?**
Heapify up moves an element towards the root, while heapify down moves an element towards the leaf level.

8. **Can a heap be a binary search tree?**
A heap is not necessarily a BST. A heap maintains parent-child ordering, whereas a BST maintains left-subtree and right-subtree ordering.

9. **What is the height of a complete binary tree containing n nodes?**
Its height is O(log n).

10. **Where are heaps used?**
Priority queues, heap sort, CPU scheduling and graph algorithms such as Dijkstra's algorithm.