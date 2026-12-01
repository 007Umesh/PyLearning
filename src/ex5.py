#Strings and lists

word = 'python'
print(word.upper())

print(word[::-1])

letter = 'programming'
vowels = 'aeiou'
count = 0
for char in letter.lower():
    if char in vowels:
        count+=1

print(count)

