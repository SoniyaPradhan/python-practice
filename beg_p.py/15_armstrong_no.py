# Armstrong number: 153
# How??? Length of 153 = 3
# 1^3 + 5^3 + 3^3 = 153

# USE:
# 1. user input
# 2. functions
# 3. f-string

def is_armstrong(number):
    # Convert number to string to get each digit
    digits = str(number)
    n = len(digits)
    
    # Calculate sum of digits raised to the power n
    total = sum(int(digit) ** n for digit in digits)
    
    # Check if total equals the original number
    return total == number

# User input
num = int(input("Enter a number: "))

# Check and print result using f-string
if is_armstrong(num):
    print(f"{num} is an Armstrong number")
else:
    print(f"{num} is not an Armstrong number")
