a=int(input("Enter the no:"))
b=int(input("Enter the no:"))

f=open("PQ3file3.txt","w")
for n in range(a,b+1):
    f.write(f"This is the table of {n}\n")
    
    for i in range (1,11):
        f.write(f"{n}x{i}={n*i}\n")
        
f.close()