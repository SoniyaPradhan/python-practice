## using simple loop

# count = 0
# with open("demo.txt", "r") as f:
#     for line in f:
#         count += 1

# print("Number of lines:", count)

## using len() function

f = open ("demo.txt", "r")
print (len(f.readlines()))
f.close()


## using list comprehension
with open("demo.txt", "r") as f:
    count = sum(1 for _ in f)  ##“Count how many lines are in the file by summing 1 for each line.”

print("Number of lines:", count)
