# Tuple Methods: Perform operations on tuples using built-in methods

# 17_September_2025 
# =================

tuple_nums = (10, 20, 30, 40, 50)

# Tuples are immutable, so most list modification methods (append, extend, insert, remove, pop, clear, sort) are NOT available
# Only two methods are available for tuples: count() and index()

print(tuple_nums)

# METHOD 1: index(): Returns the index of a specified value - returns the index of the first occurrence of the value
print(tuple_nums.index(10))   # returns 0
print(tuple_nums.index(30))   # returns 2

# If the value does not exist -> ValueError
# print(tuple_nums.index(100)) # ValueError: tuple.index(x): x not in tuple

# METHOD 2: count(): Returns the number of times a specific element appears in the tuple
tuple_nums = (10, 20, 30, 20, 40, 20, 10, 20, 10, 20, 10)
print(tuple_nums.count(10))   # returns 4
print(tuple_nums.count(20))   # returns 5
print(tuple_nums.count(40))   # returns 1

# Other Tuple Operations (since tuples are immutable, these create new tuples instead of modifying the original)

# Concatenation
tuple1 = (1, 2, 3)
tuple2 = (4, 5)
tuple3 = tuple1 + tuple2
print(tuple3)   # (1, 2, 3, 4, 5)

# Repetition
tuple4 = (1, 2)
print(tuple4 * 3)   # (1, 2, 1, 2, 1, 2)

# Slicing
tuple5 = (10, 20, 30, 40, 50, 60)
print(tuple5[1:4])   # (20, 30, 40)
print(tuple5[::-1])  # (60, 50, 40, 30, 20, 10) reversed tuple

# Membership
print(20 in tuple5)  # True
print(100 in tuple5) # False

# Looping through tuple
for item in tuple5:
    print(item)

# NOTE: Since tuples are immutable, if you need to modify them (add, remove, change elements),
# you must first convert them to a list, perform the operation, and then convert back to a tuple.

tuple6 = (10, 20, 30)
temp_list = list(tuple6)   # convert to list
temp_list.append(40)       # modify
tuple6 = tuple(temp_list)  # convert back to tuple
print(tuple6)              # (10, 20, 30, 40)
