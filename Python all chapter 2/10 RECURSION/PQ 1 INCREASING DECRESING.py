def countup(n):
    if n == 0:  
        return 
    print(n) 
    countup(n - 1)  
    print(n) 

countup(5)