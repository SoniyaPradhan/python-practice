#Writee a recursive function to print all the elements in a list.(use list and index as parameter)
def print_list(list, idx):
    if(idx == len(list)):
        return
    print(list[idx])
    print_list(list, idx + 1)

fruits = ["mango", "litchi", "apple", "banana"]

print_list(fruits, 0)