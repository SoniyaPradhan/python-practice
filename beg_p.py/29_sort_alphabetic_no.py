#program to sort words in alphabetic order

words = input("Enter words separated by spaces: ")

word_list = words.split()

word_list.sort()

print("Words in alphabetical order:")
for word in word_list:
    print(word)
