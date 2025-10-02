# replace the good with verygood
a=str(input("Enter the text: "))
# it open the file 
with open("PQ5file5.txt") as f:
# it access the real file
    data =f.read() 
content=data.replace("very nice",a)

with open("PQ5file5.txt","w") as f:
    f.write(content)
