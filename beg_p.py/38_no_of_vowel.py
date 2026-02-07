
# Program to count the number of each vowel in a string

text = input("Enter a string: ").lower()

vowels = "aeiou"

vowel_count = {v: 0 for v in vowels}

for char in text:
    if char in vowel_count:
        vowel_count[char] += 1

print(vowel_count)

