# Check if a user input is prime
# Prime number is only divisible by 1 and itself
# 1 is not a prime number

# Use 
# 1. User input
# 2. Functions
# 3. f-strings

# Additional Tasks -> Optimize the program

def is_prime(number):
    if number < 2:
        return False
    
    for i in range (2, number):
        if number %i == 0:
            return False
        
    return True
    
user_input = input("Enter the number here:")
number = int(user_input)
if is_prime(number):
    print(f"{number} is prime")
else:
    print(f"{number} is not prime")

#The f The F in f-string stands for “formatted” string.
#It allows you to embed expressions or variables directly insidea string using curly braces {}.