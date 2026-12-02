#factorial number
num = int(input("Enter a number : ").strip())
fact = 1
if num <0:
    print("Invalid, factorial is only for +ve numbers")
elif num == 0 or num ==1:
    print("Factorial is 1!")
else:
    for i in range(1,num+1,1):
        fact = fact * i
    print(fact)