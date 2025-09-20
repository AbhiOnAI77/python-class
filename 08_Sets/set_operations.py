# Set Operations (as sets are mutable type of data)

# METHOD 1: add(): add element to set
s1 = {10,20,30,40,50}
print(s1)
s1.add(60)
#s1.add(70,80) #TypeError: set.add() takes exactly one argument (2 given)
print(s1)

# METHOD 2: update() : adds multiple elements of iterables only 
s1 = {10,20,30,40,50}
print(s1)
s1.update([60,70,80])
print(s1)

# METHOD 3: remove() : remove elements 
s1 = {10,20,30,40,50}
print(s1)
s1.remove(20)
#s1.remove(90) # KeyError: 90 - you will see this error if you try to remove something that isn't in the set to begin with
print(s1)

# METHOD 4: discard() : remove elements but even when you try to remove an element not in set, you will not see the error
s1 = {10,20,30,40,50}
print(s1)
s1.discard(20)
print(s1)
s1.discard(90)
print(s1)

# METHOD 5 : clear() : removes all elements, empties the set
s1 = {10,20,30,40,50}
s1.clear()
print(s1)

# METHOD 6 : pop() : removes a random element 
s1 = {10,20,30,40,50}
print(s1)
s1.pop()
print(s1)

# NOTE: Sets are Mutable (add, remove)

# METHOD 7: copy() : creates a backup copy
## Approach 1
s1 = {10,20,30,40,50}
print(s1)
s1_bk = s1.copy() #backup copy / shallow copy
print(s1_bk)
s1_bk.add(60)
print(s1)
print(s1_bk) #The new element 60 is only added here 

## Approach 2
s1 = {10,20,30,40,50}
print(s1)
s1_bk = s1
print(s1_bk)
s1_bk.add(60)
print(s1)
print(s1_bk)


##################################################
print("===========================================")
# Set specific operations (math-related)

s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}

# METHOD 1: union(): combines elements from both sets 
print("Union output")
print()
print(s1.union(s2))
print(s1 | s2) # pipe symbol does the same thing as union
print()

# METHOD 2: intersection() : extract only common elements 
print("Intersection Output")
print()
print(s1.intersection(s2))
print(s1 & s2)
print()

# METHOD 3: intersection_update(): extract only common elements, also update the calling set (here s1 is the calling set)
print("Intersection & Update Output")
s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}

print(s1.intersection_update(s2))
print(s1)
print(s2)

# METHOD 4: difference() : removes the elements which also occur in other sets ()
print("Difference Output")
s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}

s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}
print(s1.difference(s2))
print(s1 - s2)
print(s2 - s1)

# METHOD 5: difference_update() : removes the elements which also occur in other set (common elements), updates calling set
print("Difference and Update Output:")
s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}

print(s1.difference_update(s2))
print(s1)
print(s2)

# METHOD 6: symmetric_difference() : removes common elements and takes the remaining elements left in both sets and puts them together
print("Symmetric Difference Output")
s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}

print(s1.symmetric_difference(s2))
print(s1 ^ s2)

# METHOD 7: issubset() : checks if given set is subset of another set 
s1 = {10,20,30,40,50,60}
s2 = {40,50}
s3 = {80,90}

print(s2.issubset(s1))
print(s3.issubset(s1))

# METHOD 8: issuperset() : checks if given set is superset of another set 

s1 = {10,20,30,40,50}
s2 = {40,50}
s3 = {80,90}

print(s1.issuperset(s2))
print(s2.issuperset(s3))

# METHOD 9: isdisjoint() : checks if two sets have no common elements
s1 = {10,20,30,40,50}
s2 = {40,50}
s3 = {80,90}

print(s1.isdisjoint(s2))
print(s1.isdisjoint(s3))

# all 17 operations are covered above.

# Frozen Set: Immutable Sets (this is a separate class) (tuples are immutable type of lists; just like that frozen sets are immutable type of sets)
fz_set = frozenset({10,20,30,40,50})
print(type(fz_set))
print(dir(fz_set))

fs1 = frozenset({10,20,30,40,50})
fs2 = frozenset({40,50,60,70,80})
print(fs1.union(fs2))

