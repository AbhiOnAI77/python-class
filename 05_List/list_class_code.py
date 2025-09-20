# Lists in Python

## First, we create an empty list
empty_list = []
print(type(empty_list)) # returns <class 'list'> 
print(empty_list)

## Store data in list - (method 1) the code below uses symbols [] to create a list and store data in it
num_list = [10, 20, 30, 40, 50]
print(num_list)

string_list = ["python", "django", "scripting"] #lists are used to keep homogeneous data (all elements of the same type)
print(string_list) 

mixed_list = [10, "python", 20.5, True] #lists can also keep heterogeneous data (elements of different types)
print(mixed_list)

## method 2 - using list class to create a list
num_list = list([10, 20, 30, 40, 50])
print(num_list) 

num_list = [10] #in this case, a list with one element is created
print(num_list)

#num_list = list(10) # by inputting only one value in the list function, it throws an error as int is not iterable
#print(num_list) 

num_list = list([10]) # __iter__ -> use dir(num_list)
print(num_list)

## Accessing elements in a list
num_list = [10, 20, 30, 40, 50]
print(num_list[0]) # returns 10 - first element in the list
print(num_list[1]) # returns 20 - second element in the list
print(num_list[4]) # returns 50 - fifth element in the list
# print(num_list[5]) # throws index error as the list has only 5 elements
print(num_list[-1]) # returns 50 - last element in the list
print(num_list[-2]) # returns 40 - second last element in the list
print(num_list[-5]) # returns 10 - first element in the list
# print(num_list[-6]) # throws index error as the list has only 5 elements

## Slicing in a list

print(num_list[:]) # returns the entire list [10, 20, 30, 40, 50]
print(num_list[::]) # returns the entire list [10, 20, 30, 40, 50]

print(num_list[1:3:]) # returns [20, 30] - elements from index 1 to index 2 (3-1=2 elements)

print(num_list[::2]) # returns [10, 30, 50] - elements from index 0 to end with a step of 2
print(num_list[::-1]) # returns [50, 40, 30, 20, 10] - elements from end to start with a step of -1 (reverses the list)

# Memory Management in Lists
## Although two lists may have the same content, they are stored at different memory locations and hence have a different behaviour
## This is unlike primitive data types like int, float, etc where two variables with the same value point to the same memory location

num_list_1 = [10, 20, 30, 40, 50]
num_list_2 = [10, 20, 30, 40, 50]

print(id(num_list_1))
print(id(num_list_2))
print(num_list_1 is num_list_2) # returns False as both lists are stored at different memory locations

# Accessing Errors 

num_list = [10, 20, 30, 40, 50]

print(num_list[0])
#print(num_list[10]) # IndexError: list index out of range (throws index error as the list has only 5 elements)

num = 50
num *= 5
print(num)

# do some action on each element
num_list = [10, 20, 30, 40, 50]
for num in num_list:
    print(num)
    print(num * 5)

# using range to work with list
num_list = list(range(0, 26, 5)) # creates a list of numbers from 0 to 25 with a step of 5 - multiples of 5
print(num_list)

# Perform conditional logic on each element of the list
days = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday']
day = input("Enter day name in week:") # e.g. Monday, Tuesday, etc
day = day.lower() # convert input to lowercase to make the comparison case insensitive

if day in days:
    print(f"{day} is a valid day")
else:
    print(f"{day} is not a valid day")

# List Methods 

list = [10]
print(dir(list)) # returns all the methods available for list object

# Random note: list.append(20) # appends 20 to the end of the list






