def power(a,b):
    if(b==0):
        return 1
    else:
        return a*power(a,b-1)
        
    
print(power(5,3))   

# for multiplication return 1