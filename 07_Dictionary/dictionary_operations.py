# Dictionary Operations

# METHOD 1: update(): adds/updates dict items
fruits_dict = {"a":"apple","b":"banana"} #a and b are keys
print(fruits_dict)

fruits_dict.update({"c":"cherry"}) #adding
print(fruits_dict)

fruits_dict.update({"a":"avocado"}) #updating
print(fruits_dict)

# METHOD 2: pop(): removes item with specific key 
fruits_dict = {"a":"apple", "b": "banana"}
print(fruits_dict)

#fruits_dict.pop() #TypeError: pop expected at least 1 argument, got 0
fruits_dict.pop("a")
print(fruits_dict)

#fruits_dict.pop("c") #KeyError: 'c'
print(fruits_dict)

# METHOD 3: popitem(): removes last item
fruits_dict = {"a":"apple","b":"banana"}
print(fruits_dict)
fruits_dict.popitem() 
print(fruits_dict)

# METHOD 4: clear(): removes all items (i.e. empties the dictionary)
fruits_dict = {"a": "apple", "b":"banana"}
print(fruits_dict)
fruits_dict.clear()
print(fruits_dict)

# METHOD 5: get()
fruits_dict = {"a": "apple", "b": "banana"}
print(fruits_dict)
print(fruits_dict.get("b"))
print(fruits_dict.get("c")) #if key doesn't exist -> output is None

# METHOD 6: keys(): returns all the keys 
fruits_dict = {"a":"apple", "b":"banana"}
print(fruits_dict)

print(fruits_dict.keys())

only_keys = fruits_dict.keys()
for key in only_keys: 
    print(key)

for key in fruits_dict:
    print(key)

# METHOD 7: values(): returns all values
fruits_dict = {"a":"apple", "b":"banana"}
print(fruits_dict)

print(fruits_dict.values())

### 2 ways to write the same loop
for value in fruits_dict.values(): 
    print(value)

only_values = fruits_dict.values()

for value in only_values: 
    print(value)

# METHOD 8: items(): returns both keys and values in a dictionary
fruits_dict = {"a":"apple", "b":"banana"}
print(fruits_dict)

print(fruits_dict.items()) #returns output in the form of a tuple 
keys_values = fruits_dict.items()

for item in keys_values:
    print(item) #returns output in the form that each item is returned as a tuple in a new row
    print(item[0])

# METHOD 9: copy(): create a shallow copy
fruits_dict = {"a": "apple", "b":"banana"}
print(fruits_dict)

bk_fruits_dict = fruits_dict.copy()
print(bk_fruits_dict)

bk_fruits_dict.update({"c":"cherry"})
print(fruits_dict)
print(bk_fruits_dict)
print("==============")

# METHOD 10: setdefault() - Returns value of a key and if not present, then sets it
# if the key is present, will not update
fruits_dict = {"a":"apple","b":"banana"}
print(fruits_dict)

print(fruits_dict.setdefault("b","blackberry")) #CASE 1: "b" key is present, so will not update
print(fruits_dict)

print(fruits_dict.setdefault("c","cherry")) #CASE 2; "c" key is not present, so will update
print(fruits_dict)
