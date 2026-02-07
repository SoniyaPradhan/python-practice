# program to display the calander

import calendar

year = int(input("Enter year (e.g. 2025): "))
month = int(input("Enter month (1-12): "))

calender = calendar.month(year,month)
print(calender)