def table(n):
    if n==0:
        return 1
    else:
        return n*table(n-1) 
        
print(table(5))


