#frequency of words in sentence using logic
import string


inputvalue  = "Test fast, test often! Great QA tests catch bugs early, and great tests save time."
wordlist =[word.strip(string.punctuation).lower() for word in inputvalue.split()]

word_count = {}
for word in wordlist:
    if word in word_count:
        word_count[word] +=1
    else:
        word_count[word] =1

print(word_count)