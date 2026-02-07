# Find the number of words in a sentence
# Example: "How are you?"   ->  3

# USE:
# 1. user input
# 2. functions
# 3. f-string

def count_words(sentence):
    # split sentence by spaces and count the words
    words = sentence.split()
    return len(words)

# User input
user_sentence = input("Enter a sentence: ")

# Call function and print result using f-string
print(f"The number of words in your sentence is: {count_words(user_sentence)}")
