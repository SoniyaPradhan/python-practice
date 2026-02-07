#loop
# Q1 print nos from 1 - 1000
i = 1

while i <= 1000:
    print (i)
    i += 1

#Q2 print nos from 100 - 1
i = 100

while i >= 1:
    print (i)
    i -= 1

#Q3 print multiplication table of no n
n = int(input("enter number: "))
i = 1

while i <= 10:
    print (n*i)
    i += 1

#Q4 print given elements using loop [1, 4, 9, 25, 36, 49, 64, 81, 100]
nums = [1, 4, 9, 25, 36, 49, 64, 81, 100]

idx = 0
while idx < len(nums):
    print(nums[idx]) #nums[0], nums
    idx += 1

#Q5 search for number x in tuple using loop [1, 4, 9, 25, 36, 49, 64, 81, 100]
nums = (1, 4, 9, 25, 36, 49, 64, 81, 100)
x = 49

idx = 0
for el in nums:
    if(el == x):
        print("number found at idx", idx)
    idx += 1