def palindrome(s):
    s1 = s.lower()
    if s1.replace(" ","") == s1[::-1].replace(" ",""):
        print(s+" is palindrome")
    else:
        print(s+" is not palindrome")

data = input("Enter a word or sentence")

palindrome(data)

print(
[(x,x**2) for x in range(6)]
)

vec = [[1,2,3], [4,5,6], [7,8,9]]

print(
    [num for elem in vec for num in elem]
)

sets = {x for x in 'abracadabra' if x not in "abc"}
print(sets)