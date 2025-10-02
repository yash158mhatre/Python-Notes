# chek message contain following word or not
a1="well done"
a2="very good"
a3="good work"
message=input("Enter the commnent: ")

if((a1 in message) or (a2 in message) or (a3 in message)):
    print("you have good performance")
else:
    print("You need litle bit of improvement")    
