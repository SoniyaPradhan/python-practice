# program to append to a file
# append() is a built-in list method used to add a single item at the end of a list.


f = open ("file.txt", "a")
t = "\nthis is my file"

for i in range (0,5):
    f.write(t)
f.close()