data1=open("Q7A Check for duplicate.txt")
read=data1.read()
data2=open("Q1Atestfile1.txt")
reading=data2.read()
if (read==reading) :
 print("yes this both content are same")
else:
    print("no")
data1.close()
data2.close()