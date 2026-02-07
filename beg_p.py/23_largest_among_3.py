#program to find largest among 3 number

num1 = float(input("Enter a number: "))
num2 = float(input("Enter a number: "))
num3 = float(input("Enter a number: "))

if (num1 > num2) and (num1 > num3):
 print(num1,"is Largest number.")
elif (num2 > num1) and (num2 > num3):
 print(num2,"is Largest number.")
else:
 print(num3,"is Largest number.")



    
