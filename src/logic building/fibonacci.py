a,b = 0,1
num = int(input("Enter a range for fibonacci").strip())

for i in range(num): #if num = 10, in for loop it will print first 10 fibonacci number
    print(a)
    a,b = b, a+b

while a >10: # here in while loop, number prints untill the value of a is less than 10, ends once a reaches >= 10
    print(a)
    a,b = a+b