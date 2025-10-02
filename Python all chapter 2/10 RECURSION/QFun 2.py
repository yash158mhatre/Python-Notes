def calculator ():
    print("1 addition \n2 subtraction \n3 multipliication \n4 division \n5 remaimder")
    c=int (input("Enter your choice: "))
    m=int (input("Enter your no: "))
    n=int (input("Enter your no: "))
    if c==1:
        print(f"{m+n} is the addition" )
    elif c==2:
        print(f"{m-n} is the subtraction" )
    elif c==3:
        print(f"{m*n} is the multiplication" )
    elif c==4:
        print(f"{m/n} is the division" )
    elif c==5:
        print(f"{m%n} is the remainder" )

calculator()        