# Function is use to reuse block of code 
# it is use to reduce the length of code
# we can give any name to function 
def one():
    print("you use avarage function")
def second():
    print("you use greatest function") 
    # FUNCTION DEFINATION   
def avg():# FUCTION CALL
    one() # here you call one function
    a=int(input("Enter the no: "))
    b=int(input("Enter the no: "))
    avarage=(a+b)/2
    print(avarage)
# avg () use to call function
avg()

def  greater ():
    second()
    a=int(input("Enter the no: "))
    b=int(input("Enter the no: "))
    if (a>b):
        print(f"{a} is greater")
    else:
        print(f"{b} is the greatest no")

greater() 

# There are two type of function 
# BUILT IN FUNCTION 
# EX print() input() for 
# USER DEFINED FUNCTION
# avg(),greater()