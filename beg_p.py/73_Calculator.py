print("-----Mini Calculator-----")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print (" Press 1 for addition \n Press 2 for subtraction \n Press 3 for multiplication \n Press 4 for division")

choice = int(input("Enter your choice from 1 - 4: "))

if choice == 1:
    print("The addition of two number is",num1 + num2)
elif choice == 2:
    print("The subtraction of two number is", num1 - num2)
elif choice == 3:
    print("The multiplication of two number is", num1 * num2)
elif choice == 4:
    print("The division of two number is", num1 % num2)
else:
    print("Invalid input!!")