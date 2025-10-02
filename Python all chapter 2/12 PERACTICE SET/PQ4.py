# make the table and store the table in different txt files 
a=int(input("Enter the no: "))
b=int(input("Enter the no: "))
for n in range (a,b+1):
    # this create a subfiles in main file upto n range
    f=open(f"tables/tables{n}.txt","w")
    for i in range (1,11):
        #this writes in each subfile
        table=(f"{n}x{i}={n*i}\n")
        f.write(table)
    f.close()
        