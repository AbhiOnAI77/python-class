# List Methods: Perform operations on lists using built-in methods

# 16_September_2025 
# =================

list = [10] 
#print(dir(list)) # returns all the methods available for list object

list_nums = [10, 20, 30, 40, 50]

# METHOD 1: append(): Adds an element to the end of the list
# list_nums.append() # TypeError: append() takes exactly one argument (0 given)
# list_nums.append(60, 70) # Type Error: list.append() takes exactly one argument (2 given)
list_nums.append(60)
print(list_nums)

# METHOD 2: extend(): Adds elements of an iterable list and adds each element to the list individually
## Note: designed for adding multiple elements to the list
list_nums = [10, 20, 30, 40, 50]
list_nums.extend([60, 70])
print(list_nums)

# To use extend() for one element, we need to pass it as an iterable (like a list or tuple)
list_nums.extend([60])
# list_nums.extend([60],[70]) # TypeError: extend() takes exactly one argument (2 given)
list_nums.extend([70,80,90])
print(list_nums)

# METHOD 3: insert(): Inserts an element at a specified index - other elements are shifted to the right and not replaced
list_nums = [10, 20, 30, 40, 50]
print(list_nums)
# list_nums.insert() # TypeError: insert() takes exactly 2 arguments (0 given)
list_nums.insert(2, 25) # inserts 25 at index 2
print(list_nums)

list_nums.insert(10, 100) # if index is out of range, adds element to the end of the list
print(list_nums)

list_nums.insert(0, 5) # inserts 5 at index 0
print(list_nums)

# to replace an element at a specific index, we can directly access the index and assign a new value
list_nums[0] = 0
print(list_nums)

# METHOD 4: pop(): Removes an element in list at a specified index and returns the removed element
list_nums = [10, 20, 30, 40, 50]
# removed_element = list_nums.pop() # removes and returns the last element in the list if no index is specified
removed_element = list_nums.pop(2) # removes and returns the element at index 2
print(removed_element)
print(list_nums)

#removed_element = list_nums.pop(10) # IndexError: pop index out of range (throws index error as the list has only 4 elements)
#print(list_nums)

# METHOD 5: remove(): Removes the first occurrence of a specified element in the list
list_nums = [10, 20, 30, 40, 50]
print(list_nums)

# list_nums.remove() # TypeError: remove() takes exactly one argument (0 given)
# list_nums.remove(1) # ValueError: list.remove(x): x not in list (throws value error as 1 is not in the list)

list_nums.remove(10)
print(list_nums)

list_nums = [10, 20, 30, 40, 50, 10, 30, 10] 
#my requirement is to remove all 10s from this list
while 10 in list_nums:
    list_nums.remove(10)
print(list_nums)

# METHOD 6: clear(): Removes all elements from the list
list_nums = [10, 20, 30, 40, 50]
print(list_nums)
list_nums.clear()
print(list_nums)

# NOTE: With above observations, we can say list is a mutable data type as we can 
# change its content without changing its identity (memory location)

# METHOD 7: index(): Returns the index of a specified value - returns the index of the first occurrence of the value
list_nums = [10, 20, 30, 40, 50]
print(list_nums)

#list_nums.index() # TypeError: index expected at least 1 argument, got 0 
# list_nums.index(1) # ValueError: 1 is not in the list 

index = list_nums.index(10) # returns index value 0 
print(index)

index = list_nums.index(30) # returns index value 2
print(index)

#index = list_nums.index(80) # ValueError: 80 is not in list
#print(index)

# METHOD 8: index() with start and end parameters
list_nums = [10, 20, 30, 20, 40, 20, 10, 20, 10, 20, 10]

# value, start 
print(list_nums.index(20,2)) # returns 3 - first occurrence of 20 after index 2

# value, start, stop
print(list_nums.index(20, 4, 8)) # returns 5 - first occurrence of 20 after index 4 and before index 8

# METHOD 8: count(): Returns the number of times a specific element appears in the list
list_nums = [10, 20, 30, 20, 40, 20, 10, 20, 10, 20, 10]

#count_10 = list_nums.count() # TypeError: count expected at least 1 argument, got 0
count_10 = list_nums.count(10) # returns 4 - number of times 10 appears in the list
print(count_10) 

count_40 = list_nums.count(40) # returns 1 - number of times 40 appears in the list
print(count_40)

list = [10]
print(dir(list))

# METHOD 9: REVERSE() - Reverses the elements in the list 
list_nums = [10, 20, 30, 40, 50]
print(list_nums)
print(list_nums.reverse()) 

# METHOD 10: SORT(): Sort the elements of list 
list_nums = [20, 10, 30, 50, 40] 
print(list_nums)
print(list_nums.sort(reverse=True)) #by default, reverse is false
print(list_nums)

# METHOD 11: Sort with Text
list_courses = ["c","python","java","cloud"]
print(list_courses)
print(list_courses.sort())
print(list_courses)

## In the case of having mixed data - we cant compare integer with strings so you will see TypeError

list_mix = [20, 10, "c", "python", 30, 50, 40]
print(list_mix)
# print(list_mix.sort()) # TypeError 
print(list_mix)

## METHOD 12: COPY(), creates a shallow copy, meaning when we modify the backup copy, original will not be affected 
list_nums = [10, 20, 30, 40, 50]
print(list_nums)

bk_list = list_nums.copy()
print(bk_list)

bk_list.append(60)
print("Backup Copy: ", bk_list)
print("Original Copy:", list_nums)

## METHOD 13: SOFT COPY (=), meaning when we modify the backup copy, original will also be affected
list_nums = [10, 20, 30, 40, 50]
print(list_nums)

bk_list = list_nums
print(bk_list)
















