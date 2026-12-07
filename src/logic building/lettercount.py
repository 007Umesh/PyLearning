def wordfreq(data):
    word = sorted(data)
    n = len(word)
    visited = [False] * n
    output = {}

    for i in range(n):
        if visited[i]:
            continue
        count = 1
        for j in range(i + 1, n):
            if word[i] == word[j]:
                count += 1
                visited[j] = True
        output[word[i]] = count
    return output

print(wordfreq("mississippi"))

