#celsius to fehrenheit

def celsius_to_fahrenheit(x):
    fahrenheit = (x * 9/5) + 32
    return fahrenheit

user_input = input("Enter Celsius Degree : ")
number = int(user_input)

converted_celsius = celsius_to_fahrenheit(number)
print("Converted temp", converted_celsius)
