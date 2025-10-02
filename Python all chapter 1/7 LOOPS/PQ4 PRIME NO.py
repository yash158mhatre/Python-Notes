n=int(input("Enter the no: "))
for i in range (2,n,1):
    if (n%i==0):
        print(f"The {n} is composite no")
        break
else:
    print(f"The {n} is prime no")

# while 
n=int(input("Enter the no: "))
i=2
while (i<n):
    if (n%i==0):
        print(f"The {n} is composite no")
        break
    i=i+1
else:
    print(f"The {n} is prime no")
   