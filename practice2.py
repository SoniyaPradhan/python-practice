#WAP t0 print elements of a list in  a single line(list is the parameter)
cities = ["pokhara", "kathmandu", "lamjung", "chitwan"]
heroes = ["janak", "tss", "sofi"]

def print_len(list):
    print(len(list))

def print_list(list):
    for item in list:
        print(item, end=" ")

print_list(cities)
print_list(heroes)