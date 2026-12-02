# Theory

- GCD (Greatest Common Divisor) is the largest positive integer that divides two or more integers without leaving a remainder.

### Working of Euclidean Algorithm
- Take two integers, a and b.
- Divide a by b and calculate the remainder.
- Replace a with b.
- Replace b with the remainder.
- Repeat until the remainder becomes zero.
- The last non-zero value of b is the GCD.

### Example:
Find GCD of 48 and 18.
| Step | a | b | Remainder (a % b)|
|--------|--------|--------|--------|
| 1	| 48	| 18 | 12
| 2	| 18	| 12 | 6
| 3	| 12	| 6 | 0

### Time complexity
Time Complexity	\(O(\log(\min(a,b)))\)
Auxiliary Space — Iterative	\(O(1)\)
Auxiliary Space — Recursive	\(O(\log(\min(a,b)))\)

------

## VIVA
Q1. What is GCD?
GCD is the largest positive integer that divides two or more integers without leaving a remainder.

Q2. What is another name for GCD?
HCF (Highest Common Factor).

Q3. Which algorithm is commonly used to calculate GCD efficiently?
Euclidean Algorithm.

Q4. What is the main formula of the Euclidean Algorithm?
\[
GCD(a,b)=GCD(b,a\bmod b)
\]

Q5. When does the Euclidean Algorithm terminate?
When the remainder becomes zero.

Q6. What is the GCD of two coprime numbers?
1.

Q7. What is the GCD of 0 and 15?
15.

Q8. What is the time complexity of the Euclidean Algorithm?
\(O(\log(\min(a,b)))\).

Q9. What is the difference between GCD and LCM?
GCD is the greatest common divisor, whereas LCM is the smallest positive common multiple.

Q10. What is the GCD of two equal numbers?
The number itself, considering the positive GCD convention.

Q11. Can GCD be calculated for more than two numbers?
Yes. For example:
\[
GCD(a,b,c)=GCD(GCD(a,b),c)
\]

Q12. What happens if both inputs are zero?
The mathematical GCD of (0,0) is convention-dependent and is commonly defined as 0 in programming implementations.