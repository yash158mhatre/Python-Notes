n=int(input("Enter the age: "))
if n<18:
    raise ValueError("your age must be above 18")
else:
    print("You are welocom")