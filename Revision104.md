# Algorithm Revision Notes

## 1. Time and Space Complexity

- **Time complexity:** How the running time grows with input size `n`.
- **Space complexity:** How much extra memory an algorithm uses, excluding the input unless stated otherwise.
- **Asymptotic notation:**
  - `O(f(n))`: upper bound (often used for worst case).
  - `Ω(f(n))`: lower bound (often used for best case).
  - `Θ(f(n))`: tight bound.
- Ignore constants and lower-order terms: `3n² + 2n + 1 = Θ(n²)`.
- Common orders: `O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(2ⁿ) < O(n!)`.
- For sequential blocks, take the larger order. For nested loops, multiply iteration counts.
- **Auxiliary space:** Extra workspace used by the algorithm; recursion stack is included.

## 2. Recurrence Relations

A recurrence expresses the cost of a recursive algorithm in terms of smaller inputs.

- Divide-and-conquer form: `T(n) = aT(n/b) + f(n)`.
- **Master theorem:**
  - If `f(n) = O(n^(log_b a - ε))`, then `T(n) = Θ(n^(log_b a))`.
  - If `f(n) = Θ(n^(log_b a) log^k n)`, then `T(n) = Θ(n^(log_b a) log^(k+1) n)`.
  - If `f(n) = Ω(n^(log_b a + ε))` and the regularity condition holds, then `T(n) = Θ(f(n))`.
- Examples:
  - Binary search: `T(n)=T(n/2)+Θ(1)=Θ(log n)`.
  - Merge sort: `T(n)=2T(n/2)+Θ(n)=Θ(n log n)`.
  - Naive Fibonacci: `T(n)=T(n-1)+T(n-2)+Θ(1)=Θ(φ^n)`.

## 3. Min-Max Search Using Divide and Conquer

Find both minimum and maximum with fewer comparisons than scanning independently.

1. Split the array into two halves.
2. Recursively find `(min, max)` in each half.
3. Combine using two comparisons: compare the two minima and the two maxima.

- Recurrence: `T(n)=2T(n/2)+Θ(1)=Θ(n)`.
- Comparisons for `n` a power of two: approximately `3n/2 - 2`, versus `2n - 2` by separate scans.
- Space: `O(log n)` recursion stack, or `O(1)` for an iterative pairwise method.

## 4. Huffman Tree

A greedy algorithm for optimal prefix-free binary codes based on symbol frequencies.

1. Insert all symbols and frequencies into a min-priority queue.
2. Remove the two least-frequent nodes.
3. Combine them into a node whose frequency is their sum.
4. Reinsert the combined node; repeat until one root remains.
5. Label left edges `0` and right edges `1`.

- Produces prefix codes: no code is a prefix of another.
- Greedy choice: combine the two least-frequent symbols first.
- Time: `O(n log n)` with a heap; space: `O(n)`.
- Weighted path length: `Σ frequency(symbol) × code length(symbol)`.
- Used in lossless compression; decoding follows the tree from the root.

## 5. Fractional Knapsack

Items may be divided. Each item has value `v` and weight `w`.

1. Compute density `v/w` for each item.
2. Sort items in descending density.
3. Take each whole item while it fits; take the required fraction of the next item.

- Greedy choice is optimal because every unit of capacity receives the greatest available value per unit weight.
- Time: `O(n log n)` for sorting; space: `O(n)` or `O(1)` extra after in-place sorting.
- Important: this greedy method does **not** generally solve 0/1 knapsack.

## 6. 0/1 Knapsack

Each item is either selected completely or rejected. Capacity is `W`.

Let `DP[i][w]` be the best value using the first `i` items and capacity `w`.

```text
if weight[i] <= w:
    DP[i][w] = max(DP[i-1][w], value[i] + DP[i-1][w-weight[i]])
else:
    DP[i][w] = DP[i-1][w]
```

- Base cases: `DP[0][w]=0`, `DP[i][0]=0`.
- Time: `O(nW)`; table space: `O(nW)`.
- Space optimization: one-dimensional array gives `O(W)` space; iterate capacities downward to avoid reusing an item.
- This is pseudo-polynomial because complexity depends on numeric capacity `W`.

## 7. Longest Common Subsequence (LCS)

Find the longest sequence appearing in two strings in the same order, not necessarily contiguously.

For strings `X[1..m]` and `Y[1..n]`:

```text
if X[i] == Y[j]: L[i][j] = L[i-1][j-1] + 1
else:            L[i][j] = max(L[i-1][j], L[i][j-1])
```

- Base row and column are zero.
- Time: `O(mn)`; space: `O(mn)` or `O(min(m,n))` for length only.
- To reconstruct the sequence, backtrack from `L[m][n]`.
- LCS differs from longest common substring: substring must be contiguous.

## 8. N-Queens

Place `n` queens on an `n × n` chessboard so that no two share a row, column, or diagonal.

- Use backtracking: place one queen per row and try safe columns.
- A position is safe if its column, main diagonal `(row-column)`, and anti-diagonal `(row+column)` are unused.
- Worst-case time is exponential, commonly stated as `O(n!)` for row-by-row search.
- Space: `O(n)` for the column/diagonal sets, or `O(n²)` if the board is stored.
- Backtrack immediately when no safe column remains.

## 9. Maximum Flow

Given a directed network with capacities, maximize flow from source `s` to sink `t`.

Constraints:

- Capacity: `0 ≤ f(u,v) ≤ c(u,v)`.
- Conservation: incoming flow equals outgoing flow at every vertex except `s` and `t`.
- Skew symmetry in residual representation: `f(u,v) = -f(v,u)`.

The **Max-Flow Min-Cut Theorem** states that maximum flow value equals the capacity of a minimum `s-t` cut.

## 10. Ford-Fulkerson

Repeatedly find an augmenting path in the residual graph and push its bottleneck capacity.

1. Initialize all flows to zero.
2. Build residual capacities, including reverse edges.
3. Find an `s`-to-`t` path with positive residual capacity.
4. Let `Δ` be the minimum residual capacity on the path.
5. Add `Δ` along forward edges and subtract it along reverse edges.
6. Stop when no augmenting path exists.

- With integer capacities, it terminates and returns a maximum flow.
- Complexity: `O(E × |f*|)` for integer capacities, where `|f*|` is the maximum flow value.
- Using BFS to choose paths gives Edmonds-Karp: `O(VE²)`.
- Reverse residual edges allow earlier decisions to be undone.

## 11. Naive String Matching

Search pattern `P` of length `m` in text `T` of length `n` by testing every alignment.

1. Align pattern at each text position.
2. Compare characters from left to right.
3. Shift by one position after a mismatch.

- Worst-case time: `O((n-m+1)m) = O(nm)`.
- Best case can be `O(n)`; extra space: `O(1)`.
- Simple, but it does not reuse information from previous mismatches.

## 12. KMP (Knuth-Morris-Pratt)

Avoids repeated comparisons using the LPS/failure table.

- `LPS[i]` is the length of the longest proper prefix of `P[0..i]` that is also a suffix.
- Build the LPS table in `O(m)`.
- During matching, on mismatch set `j = LPS[j-1]` instead of moving the text index backward.
- Total time: `O(n+m)`; extra space: `O(m)`.
- Good for guaranteed linear-time matching.

## 13. Boyer-Moore

Compares the pattern from right to left and uses large shifts after mismatches.

- **Bad-character rule:** shift so the mismatching text character aligns with its last occurrence in the pattern.
- **Good-suffix rule:** shift to align a matching suffix with another occurrence or a matching prefix.
- Preprocessing: typically `O(m + |Σ|)` for the bad-character table, depending on implementation.
- Often sublinear in practice; basic variants can have `O(nm)` worst case.
- Space is usually `O(m + |Σ|)`.

## 14. Euclid's GCD Algorithm

Uses the identity `gcd(a,b) = gcd(b, a mod b)`.

```text
while b != 0:
    (a, b) = (b, a mod b)
return a
```

- Time: `O(log min(a,b))` arithmetic iterations.
- Space: `O(1)` iterative, `O(log n)` recursive stack.
- Extended Euclid also finds `x,y` such that `ax + by = gcd(a,b)`.

## 15. Chinese Remainder Theorem (CRT)

For pairwise coprime moduli `m₁,...,mₖ`, the system
`x ≡ aᵢ (mod mᵢ)` has a unique solution modulo `M = Πmᵢ`.

Construction:

1. Compute `M = m₁m₂...mₖ`.
2. Set `Mᵢ = M/mᵢ`.
3. Find inverse `yᵢ` such that `Mᵢyᵢ ≡ 1 (mod mᵢ)` using extended Euclid.
4. Compute `x = Σ aᵢMᵢyᵢ mod M`.

- Pairwise coprimality ensures inverses and uniqueness modulo `M`.
- For non-coprime moduli, a solution exists only when the congruences are mutually consistent.

## 16. Las Vegas Algorithms

- Always return a correct answer.
- Running time is random and may vary.
- Randomness affects the path or duration, not correctness.
- Example: randomized quicksort with random pivots; output is always sorted, but running time depends on pivots.
- A Las Vegas algorithm may restart when a randomized trial is unfavorable.

## 17. Monte Carlo Algorithms

- Run within a bounded or predictable time.
- May return an incorrect answer with small probability.
- Error probability should be stated and can often be reduced by independent repetition.
- Example: probabilistic primality tests.
- Repeating a one-sided test `k` times often reduces error exponentially, such as from `p` to `p^k`.

**Difference:** Las Vegas = always correct, variable time. Monte Carlo = fixed/controlled time, probabilistic error.

## 18. Vertex Cover

A vertex cover is a set of vertices incident to every edge.

- **Decision version:** Is there a vertex cover of size at most `k`?
- Minimum vertex cover is NP-hard for general graphs.
- For bipartite graphs, minimum vertex cover is solvable in polynomial time; by König's theorem its size equals maximum matching size.
- A simple 2-approximation: repeatedly choose an uncovered edge `(u,v)`, add both endpoints to the cover, and remove all incident edges.
- The resulting cover has size at most twice optimum.

## 19. Set Cover

Given a universe `U` and subsets `S₁,...,Sₖ`, choose as few subsets as possible whose union is `U`.

- Greedy algorithm: repeatedly choose the set covering the largest number of uncovered elements (or largest benefit per cost).
- Efficient implementation tracks uncovered elements and updates gains.
- Greedy gives an `H_n ≈ ln n + 1` approximation, where `n=|U|`.
- Exact minimum set cover is NP-hard.

## Quick Comparison Table

| Topic | Main technique | Typical time | Typical extra space |
|---|---|---:|---:|
| Min-max | Divide and conquer | `Θ(n)` | `O(log n)` recursive |
| Huffman | Greedy + min-heap | `O(n log n)` | `O(n)` |
| Fractional knapsack | Greedy by density | `O(n log n)` | `O(n)` |
| 0/1 knapsack | Dynamic programming | `O(nW)` | `O(W)` optimized |
| LCS | Dynamic programming | `O(mn)` | `O(mn)` or `O(min(m,n))` |
| N-Queens | Backtracking | Exponential | `O(n)` sets |
| Ford-Fulkerson | Augmenting paths | `O(E|f*|)` integer case | `O(V+E)` |
| Naive matching | Brute force | `O(nm)` | `O(1)` |
| KMP | Prefix/LPS table | `O(n+m)` | `O(m)` |
| Boyer-Moore | Bad character/good suffix | Often sublinear; worst `O(nm)` basic | `O(m+|Σ|)` |
| Euclid GCD | Modulo reduction | `O(log n)` | `O(1)` iterative |

## Exam Reminders

- Always state assumptions: input representation, capacity range, alphabet size, and whether space includes the input.
- Greedy algorithms require a proof of the greedy-choice property and optimal substructure.
- Dynamic programming requires overlapping subproblems and optimal substructure.
- Backtracking prunes invalid partial solutions but generally remains exponential.
- In residual networks, reverse edges are essential for correcting previous flow choices.
- Distinguish **subsequence** from **substring**, **fractional** from **0/1**, and **Las Vegas** from **Monte Carlo**.
