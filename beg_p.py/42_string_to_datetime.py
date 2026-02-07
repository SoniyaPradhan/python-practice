# Program to convert string to datetime

from datetime import datetime

# Take input (example format: 2025-09-28 14:30:00)
date_str = input("Enter date and time (YYYY-MM-DD HH:MM:SS): ")

# Convert string to datetime
datetime = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")

print(datetime)
print(type(datetime))
