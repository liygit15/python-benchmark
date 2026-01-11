# Beneath each comment write the code and print out the result to check it works

'''LISTS'''

# Create a list and assign it to a variable
new_list = []
print(new_list)
# Find the length of the list
length = len(new_list)
print(length)
# Append an item to the list
new_list.append(1)
print(new_list)
# Find the value of an item in the list a specific index
print(new_list[0])
# Set the value of an item at a specific index
new_list[0] = 5
print(new_list)
# Check whether an item is in the list
if 1 in new_list:
    print("yes")
else:
    print("no")
# Sort the list
new_list.extend([2,5,7,1])
new_list.sort()
print(new_list)
# Iterate over the list using range, printing out each element and the index
my_list = [2,5,7]
for i in range(len(my_list)):
    print(my_list[i])
# Iterate over the list without using range, printing out each element
for num in my_list:
    print(num)
'''TUPLES'''

# Create a tuple and assign it to a variable
new_tuple = ()
print(new_tuple)
# Find the length of the tuple
print(len(new_tuple))
# Find the value of an item in the tuple a specific index
my_tuple = (4,6,1,2)
print(my_tuple[0])
# Check whether an item is in the tuple
if 1 in my_tuple:
    print("yes")
else:
    print("no")
# Iterate over the tuple using range, printing out each element and the index
for i in range(len(my_tuple)):
    print(my_tuple[i])
# Iterate over the tuple without using range, printing out each element
for item in my_tuple:
    print(item)
'''STRINGS'''

# Create a string and assign it to a variable
string = "lily"
# Find the length of the string
print(len(string))
# Find the value of an character in the string a specific index
print(string[0])
# Check whether an item is in the string
if "i" in string:
    print("yes")
else:
    print("no")
# Concatenate (add) two strings together
string1 = "girl"
print(string + string1)
# Create an f-string
print(f"{string} is a cool {string1}")
# Split a string using .split
string = "cool girl is lily"
string2 = "nice"
str_list = string.split()
print(str_list)
# Join a list of strings using .join
result = (" ").join(str_list)
print(result)
# Iterate over the string using range, printing out each character and the index
for i in range(len(string1)):
    print(string1[i])
# Iterate over the string without using range, printing out each character
for item in string1:
    print(item)
'''DICTIONARIES'''

# Create a dictionary and assign it to a variable
new_dict = {"a": 1, "b":5}
# Find the length of the dictionary
print(len(new_dict))
# Add a new key/value pair
new_dict["c"] = 6
print(new_dict)
# Replace value for a given key
new_dict["c"] = 8
print(new_dict)
# Check whether a key is in the dictionary
if "d" in new_dict:
    print("yes")
else:
    print("no")
# Iterate over keys, printing each key
for key in new_dict:
    print(key)
# Iterate over over key/value pairs using .items(), printing each key and value
for alphabet, value in new_dict.items():
    print(alphabet, value)

'''SETS'''

# Create a set and assign it to a variable
new_set = set([2,6,1])
# Find the length of the set
print(len(new_set))
# Add a new element
new_set.add(9)
print(new_set)
# Remove an element
new_set.remove(2)
print(new_set)
# Check whether a element is in the set
if 6 in new_set:
    print("yes")
else:
    print("no")
# Iterate over elements, printing each one out
for num in new_set:
    print(num)
'''NUMBERS'''

# Add / subtract / multiply 2 numbers
a = 1
b = 6
print(a + b)
print(a - b)
print(a * b)

# Divide two numbers using normal (float) division
print(a / b)

# Divide two numbers using integer division
print(a // b)
# Find the modulo (remainder) of two numbers
print(a % b)
# Check whether a number is even/odd
if a % 2 == 0:
    print("even")
else:
    print("odd")
# Round a float down to an int
print(round(3.1415))

'''FUNCTIONS'''

# Write a function that takes no arguments and call it
def hello():
    print("hello")
hello()
# Write a function that takes one or more arguments and call it
def hello(a):
    print("hello",a)
hello("lily")
# Write a function that returns a value. Call the function and store the return value in a variable
def hello(a):
    return a

name = hello("girl")
'''LOOPS'''

# Write a while loop
i = 0 
while i < 6:
    print("hello")
    i += 1
# Write a for loop that loops a set number of times (e.g. 10 times)
for i in range(10):
    print(i)
'''CONDITIONALS'''

# Write an if/elif/else statement

# Write conditionals for the following operators:
# ==
# !=
# <
# >
# <=
# >=

'''NESTED DATA'''

# Write a nested list (a list of lists) and assign it to a variable
nest = [[1,2],[5,6]]
# Print an item at a specific position in the data structure (e.g. the item at a given row and column). HINT: row comes first, column comes second
print([col for row in nest for col in row])
# Iterate through the nested data structure using range
for i in range(len(nest)):
    for j in range(len(nest[i])):
        print(nest[i][j])
# Iterate through the nested data structure without using range 
for row in nest:
    for num in row:
        print(num)

'''REMINDER'''

# You're doing great and you got this!
