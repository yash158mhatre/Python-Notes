# check the string is talking about user or not

a=input("Enter your name: ")
s=input("Enter your text: ")
if(a.lower() in s.lower()):
    print (f"your name present in message: ")
else:
    print (f"your name is not present in message: ")    