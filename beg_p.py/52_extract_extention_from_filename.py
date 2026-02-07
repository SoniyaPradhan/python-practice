# Extract extention from the file name

# using os module

# import os

# file_ext = os.path.splitext("C:/Users/soniy/Desktop/PYTHON PROJECT/beg_p.py/demo.txt")
# print (file_ext)
# print(file_ext[1])

# using pathlib module

from pathlib import Path

print (Path("C:/Users/soniy/Desktop/PYTHON PROJECT/beg_p.py/demo.txt").suffix)
