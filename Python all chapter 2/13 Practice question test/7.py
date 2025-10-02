n = [10, 200, 4, 45, 99]
b=0
for i in range(0,5):
    a=n[i]
    if a>b:
        b=a
        k=i 
n[k]=0      
b=0
for i in range(0,5):
    a=n[i]
    if a>b:
        b=a 
print(b,"is the second largest no")