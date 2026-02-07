# Calculate binary in decimal number
# eg: 1011 = 1+2+0+8 = 11

# use:
# 1. function
# 2. tuple assignment

def binary_to_decimal(binary):
    reverse_binary = binary[::-1]
    decimal = 0

    for i in range(len(reverse_binary)):
        two_powered = (2**i) * int(reverse_binary[i])
        decimal = decimal + int(two_powered)

    return decimal
    
binary = input("Enter a binary number: ")

decimal = binary_to_decimal(binary)

print(f"{binary} to decimal is {decimal}")






