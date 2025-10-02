# print gives us enter also 
# when we use it seperately 
# end="" gives us print without enter
a= (int(input("enter no of rows: ")))
b= (int(input("enter no of coloumns")))
for i in range (1,a):
    for j in range(1,b):
        print("*",end="")
    print()    