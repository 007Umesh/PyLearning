# Keywords, identifiers , variables , casting

import keyword

print(keyword.kwlist)

"""['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await', 'break', '
class', 'continue', 'def', 'del', 'elif', 'else', 'except', 'finally', 'for', 
'from', 'global', 'if', 'import', 'in', 'is','lambda', 'nonlocal', 'not', 'or',
 'pass', 'raise', 'return', 'try', 'while', 'with', 'yield']"""

# variables
"""
Inside the editor, complete the following steps:
Create a variable x with the value 5
Create a variable y with the value 3.14
Create a variable z with the value "Hello"
Print the data type of each variable using type()
"""

x = 5
y = 3.14
z = "Hello"
print(type(x))
print(type(y))
print(type(z))

"""
Create a variable a and assign it the integer 5
Create a variable b and assign it the float 3.14
Create a variable c and assign it the complex number 2+3j
Print the type of each variable using type()"""

a = 5
b = 3.14
c = 2 + 3j
print(type(a))
print(type(b))
print(type(c))


"""Type casting-> coverting a type fo variables from one to another
Create a variable k with the integer value 1
Convert k to a float and store it in d
Convert k to a string and store it in e
Print d and e """
k = 1
d = float(k)
e = str(k)

print(d)
print(e)