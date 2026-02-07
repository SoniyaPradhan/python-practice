# Generate fibonnaci sequence upto user provided input
# Example: n = 7, fib sequence: 0, 1, 1, 2, 3, 5, 8

# USE:
# 1. user input
# 2. functions
# 3. f-string

def fibonacci(n):
    sequence = []
    a, b = 0, 1
    for _ in range(n):
        sequence.append(a)
        a, b = b, a + b
    return sequence

# User input
num = int(input("Enter the number of terms: "))

# Call function and print result using f-string
print(f"Fibonacci sequence up to {num} terms: {fibonacci(num)}")
