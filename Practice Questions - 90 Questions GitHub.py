# https://github.com/milaan9/90_Python_Examples/blob/main/01_Python_Introduction_examples/001%20print%20Hello%20world!.ipynb

# Python Examples
## 01_Python_Introduction_examples

# 001 print Hello world! 

print("Hello world!")

# 002 Python Program to Add Two Numbers
## Case 1: Values are hard-coded and fixed
num1 = 3.3 
num2 = 6.3
sum = num1 + num2
print('The sum of {0} and {1} is {2}'.format(num1, num2, sum))

## Case 2: Values are taken from user
num1 = float(input('Enter first number: '))
num2 = float(input('Enter second number: '))

sum = num1 + num2

print('The sum of {0} and {1} is {2}'.format(num1, num2, sum))

print('The sum is %.1f' %(num1 + num2))

# 003: Python Program to Find the Square Root 

    ## Case 1: Value is positive
num = 16 
sqrt_num = num ** 0.5 
print('The square root of the given number is %.2f' %sqrt_num)

    ## Case 2: Value is negative
import cmath 
num2 = -16
sqrt_num2 = cmath.sqrt(num2)
print('The square root of the given negative number is %.2f + %.2fi' %(sqrt_num2.real, sqrt_num2.imag))

# 004: Python Program to Calculate the Area of a Triangle
    ## Given three sides of a triangle, ABC, where a, b and c are the lengths of the sides opposite to angles A, B and C respectively.
    ## Semi-perimeter, s = (a + b + c) / 2 and area of triangle = sqrt(s * (s-a) * (s-b) * (s-c))

a = 3
b = 4
c = 5

s= (a + b + c) / 2
triangle_area = (s * (s-a) * (s-b) * (s-c)) ** 0.5

print('The area of the triangle is %.2f' %triangle_area)

# 005 Python Program to Calculate Quadratic Equation Solutions 
import cmath 
a = 15
b = 10
c = 4

disc = b**2 - 4*a*c

solution = [(-b + cmath.sqrt(disc)) / (2*a), (-b - cmath.sqrt(disc)) / (2*a)] 

print(f"First root is {solution[0]}, and the second root is {solution[1]}")

# 006 Python Program to Swap Two Variables 

x = 5
y = 10 

temp = x
x = y 
y= temp 

print(x,y)




