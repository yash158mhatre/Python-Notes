a = [4, 7, 10, 11, 16, 17, 21, 23, 29, 33]

for i in range(0, 10):
    n = a[i]
    for j in range(2, n):
        if n % j == 0:
            print(n, "composite")
            break
    else:
        print(n, "prime")
