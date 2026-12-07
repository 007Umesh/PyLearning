#frequency of words in sentence using logic
import string


inputvalue  = "Test fast, test often! Great QA tests catch bugs early, and great tests save time."
wordlist =[word.strip(string.punctuation).lower() for word in inputvalue.split()]
""" inputvalue.split()
finallist = [word.strip(string.punctuation) for word in wordlist]
"""
word_count = {}
n = len(wordlist)
visited = [False]*n
for i in range(n):
    if visited[i]:
        continue
    count = 1
    for j in range(i+1,n):
        if wordlist[i] == wordlist[j]:
            count +=1
            visited[j] = True
    word_count[wordlist[i]] = count

print(word_count)

