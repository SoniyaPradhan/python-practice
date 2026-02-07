# # using os module

# import os

# file_name = os.path.basename("C:/Users/soniy/Desktop/PYTHON PROJECT/beg_p.py/demo.txt")

# print (os.path.splitext(file_name)[0])
## 0 le file name paxadi ko .txt hataunxa


## using path module

from pathlib import Path

print (Path("C:/Users/soniy/Desktop/PYTHON PROJECT/beg_p.py/demo.txt").stem)
## .stem le file ko name matra print garna madat garxa 
## natra sabai with location print hunxa


