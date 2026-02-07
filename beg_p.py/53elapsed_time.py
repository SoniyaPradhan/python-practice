# measure the elapsed time in python

# using time module

# import time

# starting_time = time.time()   # record start time

# num = int(input("Enter a number: "))
# num1 = int(input("Enter a number: " ))
# print (num + num1)

# ending_time = time.time() # record end time

# print (ending_time - starting_time)

# using Timeit Module

from timeit import default_timer as timer

starting_time = timer()   # record start time

print("Hello World")

ending_time = timer() # record end time

print (ending_time - starting_time)



