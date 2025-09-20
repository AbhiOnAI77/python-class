# Sets  
#### Useful when there is no need of an index to establish order

## empty set 
empty_set = {}
print(type(empty_set))
print(empty_set)

## empty set should be created using class
empty_set = set() # set
print(type(empty_set))
print(empty_set)

# numbers set
num_set = {10,20,30,40,50} # unlike dictionary where you can store values and keys, set only contains values and not keys
print(type(num_set))
print(num_set) # {50, 20, 40, 10, 30} # unordered

num_set = {10,20,30,40,50,10,20} # in sets, duplicates are eliminated
print(num_set) # {50,20,40,10,30} # Unique

# Sets have no Index 
num_set = {10,20,30,40,50}
#print(num_set[0]) #TypeError: 'set' object is not subscriptable # Unindex

# String & mixed 
text_set = {"ab","good","morning"}
print(text_set)

mixed_set = {10,20,30,40,50,"ab","good","morning"}
print(mixed_set)

# Accessing
num_set = {10,20,30,40,50}
print(dir(num_set)) #check if __iter__ is there in the loop

for num in num_set: 
    print(num)

# convert set access using index 
list_nums = list(num_set)
print(list_nums[0])


