## Using string conversion

num = 12345

## Convert to string, reverse, then back to int
reversed_num = int(str(num)[::-1])

print("Original number:", num)
print("Reversed number:", reversed_num)


## using loop

n = int(input("Enter a number: "))
reversed_n = 0

while n > 0:
    digit = n % 10
    reversed_n = reversed_n * 10 + digit
    n = n // 10  ## // flow division

print("Reversed number:", reversed_n)

