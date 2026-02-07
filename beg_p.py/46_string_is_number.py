# check if string is a number 

user_input = input("Enter something here: ")

def float_check(user_input):
    try:
        float (user_input)
        return True
    except:
        return False
    
print(float_check(user_input))
