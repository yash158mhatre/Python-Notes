a = [2,5,33,25,49,53]
for i in range(0,10):
    n=a[i]
    for j in range (2,n):
        if n%j==0:
            print(n,"coposite")
            break
    else:
        print (n,"prime")
    