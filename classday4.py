# name = "NanuSuraja"
# height = 2.445666
# s = "Name: {1: .2f} height={0}".format(name, height)
# print(s)

# list functions
strings = ['Hello', 'World', 'Python']
print(' '.join(strings)) 
print(','.join(strings)) 
print('\n'.join(strings))
print('-'.join(strings)) 
print(''.join(strings)) 

# list methods
L = [1,2, 2,3] 
L2 = [4, 5] 

L.append(4) 
# L is now [1, 2, 2, 3, 4] 
last_item = L.pop()
# L is now [1, 2, 2, 3] 
index = L.index(2) 
    # index is 1 
count = L.count(2) 
    # count is 2 
L.extend(L2) # L is now [1, 2, 2, 3, 4, 5] 
combined_list = L + L2 # L is now [1, 2, 2, 3, 4, 5] # combined_list = |[1, 2, 2, 3, 4, 5, 4, 5] 
L.insert(1, 2) # L is now [1, 2, 2, 2, 3, 4, 5] 
L.remove(2) # L is now [1, 2, 2, 3, 4, 5] 
L.pop(2)

# Dictionaries

d.clear()
bird_counts= {'kea':42, 'weka':14, 'kiwi':56}
bird_counts.get('kea')
42
bird_counts.get('kereru',99)
99