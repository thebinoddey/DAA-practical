# Theory

- A Binary Search Tree (BST) is a binary tree in which every node follows this property:
- All values in the left subtree are smaller than the root node.
- All values in the right subtree are greater than the root node.
- Both left and right subtrees must also satisfy the BST property.


![Merge BST](https://www.baeldung.com/wp-content/uploads/sites/4/2021/07/merging-two-bsts.jpg)

----

### Terms and concepts used

#### Inorder traversal
Inorder traversal follows:
1. Visit the left subtree.
2. Visit the root node.
3. Visit the right subtree.
For a BST, this gives sorted values.


#### Merging sorted arrays
Suppose we have two sorted arrays:
- Array 1: [10, 20, 30, 40]
- Array 2: [15, 25, 35, 45]
We merge them into:

[10, 15, 20, 25, 30, 35, 40, 45]

We use two pointers, one for each array, and repeatedly select the smaller element.

#### Constructing a balanced BST
After merging, we construct a balanced BST by:
1. Selecting the middle element as the root.
2. Recursively constructing the left subtree from the left half.
3. Recursively constructing the right subtree from the right half.
This keeps the resulting tree's height small.


------

### Working
It has 4 steps:
1. **Create two BSTs**
Construct the two input binary search trees.

2. **Perform inorder traversal**
Convert both BSTs into sorted arrays.

3. **Merge sorted arrays**\
Combine both arrays into one sorted array using two pointers.

4. **Construct a balanced BST**
Choose the middle element as the root and recursively construct the remaining subtrees.

------

## VIVA
1. **What is a Binary Search Tree?**
A BST is a binary tree in which the left subtree contains smaller values and the right subtree contains greater values than the root.

2. **What is inorder traversal?**
Inorder traversal is a tree traversal technique that visits nodes in Left → Root → Right order.

3. **Why does inorder traversal produce sorted elements in a BST?**
Because every left-subtree value is smaller than the root, and every right-subtree value is greater than the root.

4. **Why do we merge sorted arrays instead of directly merging two BSTs?**
Merging sorted arrays is simpler and takes linear time, O(n+m), while preserving all elements.

5. **What is the two-pointer technique?**
It is a technique that uses two indices to traverse two arrays simultaneously and efficiently combine their elements.

6. **Why do we select the middle element while creating the final BST?**
Selecting the middle element helps distribute nodes evenly between the left and right subtrees, producing a balanced BST.

7. **Can we merge two BSTs with duplicate values?**
Yes, but we must define a duplicate-handling policy, such as retaining duplicates or removing them. The given insertion function ignores duplicate values within each individual BST.

8. **What is the difference between a BST and a balanced BST?**
A BST follows the ordering property. A balanced BST additionally maintains a relatively small height to improve search, insertion, and deletion performance.
