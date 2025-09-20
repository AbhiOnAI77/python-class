# Strings

s1 = "data"
s2 = 'data'
s3 = '''data'''
s4 = """data"""

print(s1)
print(s2)
print(s3)
print(s4)

print()
print()

print(type(s1))
print(type(s2))
print(type(s3))
print(type(s4))


# Multi Line Strings - use three single or double quotes

mls = '''this is a very
big line of stringnl
more lines
more line '''

print(mls)

# ' inside a string
question = "how are you?"
# answer = 'I'm fine' -> SyntaxError: Unterminated string literal
answer = "I'm fine"
print(question, answer)

# answer2 = "doing "great"" #SyntaxError: Invalid syntax
answer2 = 'doing "great'
print(question, answer2)

# answer3 = I'm find doing "great #SyntaxError: unterminated string literal
answer3 = '''i'm fine doing "great'''
print(answer3)

answer3 = """i'm fine doing great"""
print(answer4)

# Index
text = "python"
print(text)

print(text[3]) #h - case of positive indexing
print(text[0]) #p - case of positive indexing
print(text[-1]) #n - case of negative indexing - start looking for the character from the end of the string - search is from right to left
print(text[-3]) #h - case of negative indexing

# text = "python"
#print(text[0])
#print(text[1])
#print(text[2])
#print(text[3])
#print(text[4])
#print(text[5])

# Given that the approach in the code block above is not efficient, use loops to access the characters inside variable text
for character in text:
    print(character)

# len() -> Returns the number of items in an object
text = "python"
print("Length is", len(text))

# Example using list
list_data = ["dell", "lenovo","mac","acer"]
print("Brands count is", len(list_data))
print("Positive index values to be used starting zero:", len(text)-1)

# Suppose I have a long list of data in which I have some elements that are empty "", then how to exclude and make sure that the loop only looks for non-empty elements.

# len() -> does not work with numbers
num = 100
print(dir(num))
print("Length:", len(num)) #TypeError: Object of type 'int' has no len()

# Slicing in Python
text = "python"
print(text[0]) #access a particular character using index

# Access a range of characters using slicing
print(text[0:3]) # Case 1: start : stop
print(text[0:]) # Case 2: if stop is not mentioned, the slicing stops at the end of the string NOTE: this is the same as python(text[:])
print(text[2:5]) # Case 3: To access 'tho'
print(text[:4]) # Case 4: Accesses from zero index to third indexed character

# Now explore four cases with negative slicing combinations

text = "python" #for negative it goes in the positive direction from left to right

print(text[-3:])
print(text[-5:-1]) # tho
print(text[-4:-1:1]) # tho

print(text[-4:-1:-1]) #empty

## If step is positive, you go from left to right - here use: print(text[-4:-1:1])
## If step is negative, you go from right to left - here use: print(text[-1:-4:-1])
## If we don't define the step, by default the step is positive.

print(text[-4:-1:1])
print(text[-1:-4:-1])

# Reversing String

print(text[::-1]) # nohtyp ## the loop below is the same as this

text = "python"
reversed_text = ""

# Reversing string with logic
for char in text:
    reversed_text = char + reversed_text # adding each character to front yp
print("Reversed text:", reversed_text)


# Slicing in Python -- if steps are not mentioned, then default step is always 1.
text = "python"
print(text[-1])

print()
print(text[:-1]) #pytho
print(text[-4:-1]) # tho
print(text[-4:-1:1]) #tho (when step is positive, you go from left to right - just like on the number line)

print(text[-4:-1:-1]) #empty
print(text[-1:-4:-1]) # (when step is negative, you go from right to left - just like on the number line)

print(text[-4:-6:-1]) # ty

# Exercises
print(text[1:4:-1]) # empty
print(text[::-1]) # nohtyp - reverses the entire python string

text = "python"

reverse_text = ""

for char in text:
    reverse_text = char + reverse_text #adding each character to front (nohtyp)
    print(reverse_text)

# Reassigning the value in the string variable called 'text'
text = "hello"
print(text)

text = "hi"
print(text) 

# String Immutability
text = "hello"
print(text)

#### modify hello to Hello using the index concept
text[0] = "H"
print(text) #TypeError: 'str' object does not support item assignment ## by default, strings are immutable data

# String Concatenation
s1 = "Hello"
s2 = "Good Morning"

print(s1 + s2)

# Combining strings with integers
age = 30
print("My age is", age)
print(f"My age is {age}")
print(f"My age is {age} years old")

print("My Age is ", +age)
print("My Age is " + str(age)) # casting technique that converts integer into string 

# String Repetition
text = "Ha"
laugh = "HaHaHaHa"
print(laugh)

laugh_hard = laugh * 10
print(laugh_hard) 

#String Methods - Use Case 1 - Simulate Gmail Functionality
user_given_email = input("Enter your Email ID:")
format_email = user_given_email.lower() + "gmail.com" #given that user_given_email is an object of a string, pressing the dot after user_given_email will show all the functionalities

print("User given ID:"+user_given_email)
print("Gmail Auto Format ID:"+format_email)

# Simulate PAN Correction
user_given_pan = input("Enter your PAN ID:")
format_pan = user_given_pan.upper()
print("User given PAN:" + user_given_pan)
print("PAN Auto Format ID:" + format_pan)
