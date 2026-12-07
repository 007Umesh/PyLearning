print("Hello World")
#single line comments
"""
This is a comment
written in
more than just one line
"""
print("trying arguments of print function","trying arguments of print function" ,end="    ")
#add = value , Adds characters after output
print("trying arguments of print function","trying arguments of print function" ,sep="-")
#sep = "-" it will use "-" separator in between arguments or values inside print fun

a,b = 1,2
a= b
b = a+b
print(a,b)

def f(x, L=[]):
    L.append(x)
    return L

print(f(1),f(2))
s = "playwright"
print(s[1:4], s[-3:], s[::-1][:3])
print(s[::-1])

def show(*args, **kwargs):
    print(args, kwargs)
show(1,2,x=3)

nums = [1, 2, 3, 4]
print([n * n for n in nums if n % 2 == 0])

x = [1,2]
y = x
y.append(3)
print(x)

print(bool([]), bool("0"))