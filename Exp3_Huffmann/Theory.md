# Theory

- A Huffman Coding is a lossless data compression algorithm that assigns variable-length binary codes to characters based on their frequencies of occurrence.

The fundamental idea is:
- Characters that occur more frequently are assigned shorter binary codes.
- Characters that occur less frequently are assigned longer binary codes.
- No code is the prefix of another code, making decoding unambiguous.
Huffman Coding reduces the total number of bits required to represent data without losing any information.

Example:
Suppose a text contains:
- A appears 50 times.
- B appears 25 times.
- C appears 15 times.
- D appears 10 times.
Huffman Coding assigns shorter codes to A and B because they occur more frequently, while C and D receive relatively longer codes.

![Huffmann Coding](https://i.ytimg.com/vi/hOabRMHzpo8/hqdefault.jpg)

----

### Properties
- It is a lossless compression algorithm.
- It uses variable-length binary codes.
- Frequently occurring characters receive shorter codes.
- Less frequent characters receive longer codes.
- It generates prefix-free codes.
- It uses a greedy approach.
- It constructs a binary tree.
- It produces an optimal prefix code for a given set of symbol frequencies.


-----

### Working
Huffman Coding follows a greedy algorithm.

The algorithm repeatedly combines the two nodes having the smallest frequencies until only one node remains.

Steps of Huffman Tree Construction:
1. Calculate the frequency of each character in the input.
2. Create a leaf node for every character.
3. Insert all leaf nodes into a min-priority queue based on their frequencies.
4. Remove the two nodes with the smallest frequencies.
5. Create a new internal node whose frequency is the sum of the two removed nodes.
6. Make the two removed nodes the left and right children of the new node.
7. Insert the new internal node back into the priority queue.
8. Repeat steps 4–7 until only one node remains.
9. The remaining node becomes the root of the Huffman Tree.
10. Assign binary values:
    - Left edge = 0
    - Right edge = 1
11. The binary sequence from the root to a character's leaf node represents its Huffman code.


------

## VIVA
**Q1. What is Huffman Coding?**
Huffman Coding is a lossless data compression algorithm that assigns variable-length binary codes to characters based on their frequencies.

**Q2. Who developed Huffman Coding?**
David A. Huffman developed it in 1952.

**Q3. Which algorithmic technique does Huffman Coding use?**
It uses the greedy algorithm technique.

**Q4. What is the main objective of Huffman Coding?**
To minimize the total number of bits required to represent data while allowing exact reconstruction.

**Q5. What is a Huffman Tree?**
A binary tree used to generate prefix-free binary codes for characters.

**Q6. Why are frequently occurring characters assigned shorter codes?**
Because assigning shorter codes to frequently occurring characters minimizes the total weighted code length.

**Q7. What is a prefix-free code?**
A code in which no codeword is the prefix of another codeword.

**Q8. Which data structure is used to construct a Huffman Tree efficiently?**
A min-priority queue, commonly implemented using a min heap.

**Q9. What is the role of an internal node?**
An internal node combines two nodes, and its frequency equals the sum of their frequencies.

**Q10. What is the time complexity of Huffman Tree construction?**
O(n log n), where n is the number of distinct characters, using a min-priority queue.

**Q11. Is Huffman Coding lossless or lossy?**
It is lossless because the original data can be reconstructed exactly.

**Q12. Why is Huffman Coding called a greedy algorithm?**
Because at each step it combines the two nodes with the smallest frequencies, making a locally optimal choice.

**Q13. What happens when two characters have equal frequencies?**
Either can be selected first. Different tie-breaking choices may produce different valid Huffman trees, but the optimal total weighted code length remains the same.

**Q14. Can Huffman Coding assign the same code to two different characters?**
No. Each character must have a distinct codeword, and the prefix property ensures unambiguous decoding.

**Q15. What is the difference between fixed-length and variable-length coding?**
Fixed-length coding uses the same number of bits for every character, whereas variable-length coding uses different code lengths depending on frequency.


### Imp pointers
| Concept | Key point |
|--------|--------|
| Algorithm | Greedy |
| Compression | Lossless |
| Data structure | Min-priority queue / Min Heap |
| Tree | Binary tree |
| Left edge | 0 |
| Right edge | 1 |
| Frequent character | Shorter code |
| Rare character | Longer code |
| Code property | Prefix-free |
| Tree construction | Repeatedly combine two minimum frequencies |
| Construction complexity | O(n log n) |