##using loop

string = input ("Enter a string: ")
char = input ("Enter any character: ")

count = 0
for i in string:
    if i == char:
        count = count + 1

print (count)

## using count function

string = input ("Enter a string: ")
char = input ("Enter any character: ")

print (string.count(char))
