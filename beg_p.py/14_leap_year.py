# Take user input of the year: example 2024
# print: 2024 is a/ is not a leap year

# Criteria:
# 1. should be divisible by 4, and not by 100
# 2. or, should be divisible by 400

# USE:
# 1. user input
# 2. functions
# 3. f-string

def is_leap_year(year):
    # Leap year if divisible by 4 and not by 100, or divisible by 400
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        return True
    else:
        return False

# User input
year = int(input("Enter a year: "))

# Check and print result using f-string
if is_leap_year(year):
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year")
