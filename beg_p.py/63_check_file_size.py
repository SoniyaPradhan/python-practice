## os module

import os
file_size = os.stat("C:/Users/soniy/Desktop/PYTHON PROJECT/beg_p.py/demo.txt")
print (file_size)
print (file_size.st_size)

## pathlib module(modern way)

from pathlib import Path
file_size = Path("C:/Users/soniy/Desktop/PYTHON PROJECT/beg_p.py/demo.txt")
print (file_size.stat().st_size)
