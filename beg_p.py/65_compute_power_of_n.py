## using ** operator

base = int(input("Enter any Base number: "))
exponent = int(input("Enter any Exponent number: "))

result = base ** exponent  ## compute power in one step

print("The computed value is", result)


## using while loop

base = int(input("Enter any Base number: "))
exponent = int(input("Enter any Exponent number: "))

result = 1                      
while exponent != 0:
    result = result * base
    exponent = exponent - 1

print(" The computed value is", result)

## using for loop

base = int(input("Enter any Base number: "))
exponent = int(input("Enter any Exponent number: "))

result = 1
        
      ## range (start, stop, step)
for i in range (exponent, 0, -1):  
    result = result * base

print (" The computed value is", result)
