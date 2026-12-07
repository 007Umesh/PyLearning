def firstunique(s):
    data = s
    n = len(data)
    visited = [False]*n
    for i in range(n):
        if visited[i]:
            continue
        count = 1
        for j in range(i+1,n):
            if data[i] == data[j]:
                count+=1
                visited[j] = True
        if count != 1:
            return -1
    return 1


print(firstunique("aabb"))