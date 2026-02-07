# Calculate GDC(Greatest Common Divisor), use Euclidean Algorithm
# Example: Gcd of 24 and 36 is 12

# Use: 
# 1. function
# 2. Tuple Assignment

def gcd(a, b):
    # Euclidean Algorithm
    while b != 0:
        a, b = b, a % b  # Tuple assignment
    return a

# Taking input from user
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

result = gcd(num1, num2)
print(f"The GCD of {num1} and {num2} is {result}")
