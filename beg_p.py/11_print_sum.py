#take two number inputs from user, print the sum

# USE:
# 1. user input
# 2. functions
# 3. f-string

def add_nums(num1, num2):
    sum = num1 + num2
    return sum

first_num = int(input("Enter a first number: "))
second_num = int(input("Enter a second number: "))

sum = add_nums(first_num, second_num)
print(f"Sum of {first_num} and {second_num} is {sum}")