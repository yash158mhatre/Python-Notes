def length():
    a=[]
    n=int(input("Enter the size of string: "))
    for i in range (0,n):
        b=input("Enter the no elements: ")
        a.append(b)
    for j in range(0,n):    
        print(a[j],end=",")
length()        