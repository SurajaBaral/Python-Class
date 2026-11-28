def print_highest_mark(marks):
    print(max(marks))

def highest_mark(marks):
    return max(marks)

marks= [78, 92, 85]

# displays 92
print_highest_mark(marks) 

# stores 92 in top
top = highest_mark(marks)

# displays 97
marks= top+5 