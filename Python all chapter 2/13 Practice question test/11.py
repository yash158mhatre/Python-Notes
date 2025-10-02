n=[1, 3, 5, 2, 5, 4, 5, 3, 5, 3, 2, 5, 2] 
b=1 
for i in n[:]:
    a=n.count(i)
    if a>b:
        b=a
        c=i
print(c, "is occuring",b ,"times")