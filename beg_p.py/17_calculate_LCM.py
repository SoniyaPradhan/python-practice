# Calculate LCM (Least common Multiple)
# eg: LCM of 6, 8 is 24 ( smallest no divided by both no)
# forumla: a*b = GCD(a,b)*Lcm(a,b)

# USE:
# 1. user input
# 2. functions
# 3. f-string

def gcd(a, b):
    # Euclidean Algorithm to find GCD
    while b != 0:
        a, b = b, a % b
    return a

def lcm(a, b):
    # Using formula: a * b = GCD * LCM
    return (a * b) // gcd(a, b)    # // absolute division, removes the decimal

# User input
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

# Calculate LCM
result = lcm(num1, num2)

# Display using f-string
print(f"The LCM of {num1} and {num2} is {result}")
