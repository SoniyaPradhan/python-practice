# Input = 12345
# Output = 1+2+3+4+5 = 15

# USE:
# 1. List comprehension
# 2. F-strings

# Additional Task:
# 1. Take input from user

# User input
num = input("Enter a number: ")

# Sum of digits using list comprehension
digit_sum = sum([int(digit) for digit in num])

# Print result using f-string
print(f"The sum of digits of {num} is: {digit_sum}")
