# accessing index of list using for loop in python
 
# using enumerate method
# list = [34, 25, 66, 61, 20]
# for index, value in enumerate(list):   #it gonna start from if wanna start from 1 (list, start = 1)
#     print (index, value)

#not using enumerate method
list = [34, 25, 66, 61, 20]

for index in range (len(list)):
    value = list[index]
    print (index, value)

