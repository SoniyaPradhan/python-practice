## Highest Common Factor / Greatest Common Divider

def findHCF(x,y):
    if x > y:
        smaller = y
    else:
        smaller = x
    for i in range (1, smaller + 1):
        if ((x % i == 0) and (y % i == 0)):
            hcf = i
    return hcf

x = int(input("Enter a first number: "))
y = int(input("Enter a secont number: "))

print ("The Hcf of te given number is", findHCF(x, y))