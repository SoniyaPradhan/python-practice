# # using strip function

# string = (" I love python ")

# print ("Before", string)

# print ("After", string.strip())

## using regular expressions(RegEx)

import re

string = " I love python "

x = re.sub(r'^\s+|\s+$','',string)  # ^ called circumflex recurring value lai hataunxa
# ^ aagadiko space, $ paxadi ko space
print("Brfore", string)
print("After", x)