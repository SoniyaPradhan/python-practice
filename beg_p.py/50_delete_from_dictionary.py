# delete an element from a dictionary

student = {
    "name": "Sonu",
    "age": 22,
    "grade": "A",
    "city": "Kathmandu"
}

# delete using key
del student["city"]


# delete using pop
student.pop("grade")

print (student)