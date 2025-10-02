# and is used when there is requirement of 
# two condition satisfy at a same time
a=int(input("Enter the no: "))

if(a>2 and a<10):
    print(f"NO {a} is lies between 2 and 10\n")
else:
    print(f"The no {a} is not lies between  and 10\n ")

# or is use when either condition 1 or 
# condition 2 is to be required to satisfy         
b=int(input("Enter the no: "))
if(b>55 or b<10):
    print(f"NO {b} is lies between 0 and 10\n")
else:
    print(f"The no {b} is not lies between 0 and 10\n ")