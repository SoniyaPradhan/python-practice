## using lob Module n os Module

import glob, os

os.chdir("C:/Users/soniy/Desktop/PYTHON PROJECT/beg_p.py")
## file ko path copy garney ani (\) lai (/) le change garney

for files in glob.glob ("*.txt"):
    print (files)