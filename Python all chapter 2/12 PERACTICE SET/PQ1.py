# write a program to read the text from given file "file1.txt"
# and tell the twinkle word is present or not present in file

f=open("PQ1file1.txt")
data=f.read()
if ( "twinkle" in data ):
    print("yes, world twikle is present in file")
else:
    print("no, world twikle is not present in file")    
f.close() 