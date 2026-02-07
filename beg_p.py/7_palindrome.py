# Check if a string is palindrome.
# A string is palindrome if the reverse of the string is same as the original string
# Example: racecar == racecar(reverse)

# Use:
# 1. user input
# 2. functions
# 3. f-string

def is_palindrome(astring):
    astring = astring.lower()
    reversed_st = astring[::-1]
    if astring == reversed_st:
        return True
    else:
        return False
    
user_input = input("Enter your string: ")

if(is_palindrome(user_input)):
    print(f"{user_input} is a palindrome!")
else:
    print(f"{user_input} is a not a palindrome!")