a=int(input("Enter the no: "))
for i in range (1,a+1):
    if (i==1 or i==a):
        print("*"*a,end="")
    else:
         print("*" + " " * (a - 2) + "*", end="")
        # print("*",end="")
        # print(" "*(a-2),end="")
        # print("*",end="")
    print("")        