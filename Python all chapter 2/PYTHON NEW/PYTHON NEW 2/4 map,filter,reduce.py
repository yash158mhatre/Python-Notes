# map
n=[1,2,3,4,5]
square=lambda x:x*x

sn=map(square,n)

print(list(sn))

#filter 
m=[1,2,3,4,5]
def even(m):
    if m%2==0:
        return True
    
Even=filter(even,m)
print(list(Even))

from functools import reduce
#reduce function
def sum (a,b):
    return a+b
print(reduce(sum,m))
    