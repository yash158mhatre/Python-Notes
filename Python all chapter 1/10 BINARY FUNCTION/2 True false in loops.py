# a = "1234"         # correct password
# b = False          # login status (False means not logged in)

# while not b:       # loop runs until b becomes True
#     c = input("Enter your password: ")  # user enters password

#     if c == a:
#         b = True   # set b to True if password is correct
#         print("Access Granted ✅")
#     else:
#         print("Wrong password ❌ Try again.")

a=8585
b=True

while b:
    n=int(input("Enter the password:"))
    if a==n:
        print("correct")
        break
    else:
        print("Wrong")
    
