# calculate the factorial of a given number
# example: 4 factorial = 4*3*2*1. factorial of 1 & 0 = 1
# 7 = 7*6*5*4*3*2*1

# USE:
# 1. user input
# 2. functions
# 3. f-string

def factorial(n):
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

# User input
user_input = int(input("Enter a number: "))

# Call function and print result using f-string
print(f"The factorial of {user_input} is {factorial(user_input)}")
