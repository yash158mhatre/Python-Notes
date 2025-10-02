a=int(input("Enter no: "))
if(a>2):
    # if condition satisfy print 7 line runs 
    print(f"The {a} is greater than 5")
elif(a==5):
    print(f"No {a} is equal to 5")
elif(a<0):
    print(f"No {a} is negative") 
# last else if run only when non of elif
# is satisfy its condition               
else:
    # if aboves comdition is no satisfy 10 line runs
    print(f"The {a} is smaller than 5")  
