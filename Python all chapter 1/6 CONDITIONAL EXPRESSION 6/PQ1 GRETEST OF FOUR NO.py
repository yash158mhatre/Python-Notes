# find the greatest no from numbers given by user 
a=input("Enter the no: ")
b=input("Enter the no: ")
c=input("Enter the no: ")
d=input("Enter the no: ")

if(a>=b and a>=c and a>=d):
    print(f"{a} is the greatest no")
elif(b>=a and b>=c and b>=d):
    print(f"{b} is the greatest no")
elif(c>=a and c>=b and c>=d):
    print(f"{c} is the greatest no")
else:
    print(f"{d} is the greatest no")      