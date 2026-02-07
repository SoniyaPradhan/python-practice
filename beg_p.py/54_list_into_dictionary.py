# using zip() and dictionary method

# name = ["John", "Sonu", "Tss"]
# marks = [96, 97, 98]

# dictionary = zip(name, marks) # zip helps to make pair
# print (dict(dictionary))

# using zip() and list comprehension

name = ["John", "Sonu", "Tss"]
marks = [96, 97, 98]

dictionary = {key: value for key, value in zip(name, marks)}
print (dictionary)

