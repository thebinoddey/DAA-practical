
import heapq

class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq


def build_huffman_tree(chars, freq):
    heap = []

    for i in range(len(chars)):
        heapq.heappush(heap, Node(chars[i], freq[i]))

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        new_node = Node(None, left.freq + right.freq)
        new_node.left = left
        new_node.right = right

        heapq.heappush(heap, new_node)

    return heap[0]


def print_codes(root, code=""):
    if root is None:
        return

    if root.char is not None:
        print(root.char, ":", code if code else "0")

    print_codes(root.left, code + "0")
    print_codes(root.right, code + "1")


# Main
chars = ['A', 'B', 'C', 'D', 'E']
freq = [5, 9, 12, 13, 16]

root = build_huffman_tree(chars, freq)

print("Huffman Codes:")
print_codes(root)


#==========================
#Output
# Huffman Codes:
# C : 00
# D : 01
# A : 100
# B : 101
# E : 11
