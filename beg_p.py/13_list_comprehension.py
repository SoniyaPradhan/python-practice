### One-liner using list comprehension
num = int(input("Enter a number: "))

num_digits = sum(1 for digit in str(abs(num)))  ## abs = absolute value

print("Number of digits:", num_digits)


## using loop

num = int(input("Enter a number: "))
n = abs(num)   # handle negative numbers
count = 0

while n > 0:
    n = n // 10   # remove the last digit
    count += 1

print("Number of digits:", count)
