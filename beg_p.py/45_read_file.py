# read a file line by line into a list

f = open("file.txt", "r")
lines = f.readlines()     # lines = [line for line in f] (using for loop)

print (lines)

new_line = [x.strip() for x in lines]

print(new_line)