#take input n print if the number is even or odd

number = input("Enter a number: ")
number = int(number)

if number % 2 == 0:
  print(number,"Is Even Number")
else:
  print(number,"Is Odd Number")