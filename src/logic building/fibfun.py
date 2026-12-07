def fibonacci(n):
    a, b = 0, 1
    output = []
    if n <= 0:
        return []
    elif n == 1:
        return[0]
    else:
        while a<n:
            output.append(a)
            a, b = b, a + b
    return output


print(fibonacci(10))
