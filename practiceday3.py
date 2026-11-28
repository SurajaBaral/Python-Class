# text[start:end]--string slicing
# word="python"
# print(word[0:3])
# print(word[3:])- goes to end

full_name= input("Enter your first and last name: ")

# use find() to locate the space between the names
space= full_name.find(" ")

#Use string slicing to extract the first and last name
first_name = full_name[0:space]
last_name = full_name[space+1:]

# Use capitalize() on each name
first_name= first_name.capitalize()
last_name= last_name.capitalize()

#Print Hi followed by two names
print(f"Hi {first_name} {last_name}!")