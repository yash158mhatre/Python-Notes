# take a string from user and add to the file 
a = input("Enter the text here: ")  

f = open("PQ2file2.txt","a")  

f.write(f"\n{a}") 

f.close()
