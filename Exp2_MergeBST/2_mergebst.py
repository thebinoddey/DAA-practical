
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Insert into BST
def insert(root, data):
    if root is None:
        return Node(data)

    if data < root.data:
        root.left = insert(root.left, data)
    elif data > root.data:
        root.right = insert(root.right, data)

    return root


# Inorder Traversal
def inorder(root, arr):
    if root:
        inorder(root.left, arr)
        arr.append(root.data)
        inorder(root.right, arr)


# Merge two sorted arrays
def merge(arr1, arr2):
    i = 0
    j = 0
    result = []

    while i < len(arr1) and j < len(arr2):
        if arr1[i] < arr2[j]:
            result.append(arr1[i])
            i += 1
        else:
            result.append(arr2[j])
            j += 1

    while i < len(arr1):
        result.append(arr1[i])
        i += 1

    while j < len(arr2):
        result.append(arr2[j])
        j += 1

    return result


# Convert sorted array into balanced BST
def sorted_to_bst(arr, start, end):
    if start > end:
        return None

    mid = (start + end) // 2

    root = Node(arr[mid])

    root.left = sorted_to_bst(arr, start, mid - 1)
    root.right = sorted_to_bst(arr, mid + 1, end)

    return root


# Display inorder traversal
def display(root):
    if root:
        display(root.left)
        print(root.data, end=" ")
        display(root.right)


# Main Program
root1 = None
root2 = None

# First BST
for x in [30, 20, 40, 10, 25]:
    root1 = insert(root1, x)

# Second BST
for x in [60, 50, 70, 45, 55]:
    root2 = insert(root2, x)

# Convert BSTs into sorted arrays
arr1 = []
arr2 = []

inorder(root1, arr1)
inorder(root2, arr2)

print("First BST:", arr1)
print("Second BST:", arr2)

# Merge arrays
merged = merge(arr1, arr2)

print("Merged Array:", merged)

# Construct balanced BST
root3 = sorted_to_bst(merged, 0, len(merged) - 1)

print("Merged BST (Inorder):")
display(root3)

# ========================
# Outputs: 
# First BST: [10, 20, 25, 30, 40]
# Second BST: [45, 50, 55, 60, 70]
# Merged Array: [10, 20, 25, 30, 40, 45, 50, 55, 60, 70]
# Merged BST (Inorder):
# 10 20 25 30 40 45 50 55 60 70

# Time complexity:
# Inorder traversal of BST 1	O(n)
# Inorder traversal of BST 2	O(m)
# Merging two arrays	O(n + m)
# Building balanced BST	O(n + m)
# Displaying final BST	O(n + m)

# overall time complexity = O(n + m)
# Overall space complexity = O(n + m) Auxiliary space includes the two traversal arrays, merged array, and recursion stack.