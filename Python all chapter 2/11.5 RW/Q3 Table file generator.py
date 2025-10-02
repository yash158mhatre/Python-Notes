n=int(input("Enter the no : "))
data=open(f"Tables/table of {n}.txt","w")
for i in range (1,11):
    data.write(f"{n*i}\n")
data.close    