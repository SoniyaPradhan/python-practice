##“return multiple values to a function”,
## it means a function in Python can give back more
## than one result when it finishes running.

## using tuple unpacking

def calculate(a, b):
    add = a + b
    sub = a - b
    mul = a * b
    return add, sub, mul   # returns a tuple

# Unpack values into separate variables
x, y, z = calculate(10, 5)

print("Addition:", x)
print("Subtraction:", y)
print("Multiplication:", z)


## using dictionary

def math_ops(a, b):
    return {
        "Addition": a + b,
        "Subtraction": a - b,
        "Multiplication": a * b,
        "Division": a / b if b != 0 else None
    }

result = math_ops(10, 5)

print(result)                
print(result["Addition"]) 
print(result["Division"])    


