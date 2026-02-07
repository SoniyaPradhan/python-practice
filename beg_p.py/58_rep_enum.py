## enum used when set of name lai bound, represent garnu parxa
## mostly used with classes

from enum import Enum

class smartphone(Enum):
    samsung = 1
    nokia = 2
    apple = 3

print (smartphone.samsung)
print (smartphone.samsung.name)
print (smartphone.samsung.value)

