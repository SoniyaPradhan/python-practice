# python program to check if a key is already present in a dictionary

my_dict = {"name": "Soniya", "age": 24, "city": "St. Louis"}

key = input("Enter the key to check: ")

if key in my_dict:
    print(f"The key '{key}' is present in the dictionary.")
else:
    print(f"The key '{key}' is NOT present in the dictionary.")
