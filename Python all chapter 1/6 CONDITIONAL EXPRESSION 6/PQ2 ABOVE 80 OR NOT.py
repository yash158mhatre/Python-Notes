# to calculate the percentage
a=int(input("Enter the no: "))
b=int(input("Enter the no: "))
c=int(input("Enter the no: "))
d=int(input("Enter the no: "))
e=int(input("Enter the no: "))
t=(a+b+c+d+e)/5
if(t>80):
    print(f"{t}% is more than 80")
elif(t==80):
    print(f"{t}% is equal to 80")
else:
    print(f"{t}% is smaller than 80")      