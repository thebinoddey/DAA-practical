
def gcd(a, b):
    while b != 0:
        a, b = b, a % b

    return abs(a)


# Main
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

result = gcd(a, b)

print("GCD =", result)


#=================================
# Output: 
# Enter first number: 48
# Enter second number: 18
# GCD = 6

# Formula: GCD(a,b) = GCD(b, a mod b)

# Time complexity: O(log(min(a,b)))