## anagram they have same no of digits n same alphabet 
##         eg,  listen : silent
##              race   : care
##              evil : vile

print ("Program to check Anagram!!")
a1 = input("Enter a a1: ")
a2 = input("Enter a a2: ")

if len(a1) == len(a2):   ##sorted is used to rearrange in ascending order
    a1_sorted = sorted(a1)
    a2_sorted = sorted(a2)

    if a1_sorted == a2_sorted:
        print ("The string is an Anagram.")
    else:
        print ("The string is not Anagram.")

else:
    print ("The string is not Anagram.")