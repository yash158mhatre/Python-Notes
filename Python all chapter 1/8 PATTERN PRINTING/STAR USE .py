a = 5
# here a is the no of repeation
print("*" * a)
print("\n")

# * is used to create reoeation and condition at a time
b = int(input("Enter the no: "))  
# here b is the number of repetitions

# b > 5 is the condition; if it is true, 
# * will print b times
# end="" means it ends with the specified string
print("*"*b*(b>5),end="\ncondition is true\n")

# If the condition is not true,
#  this line will execute
print("condition is not true"*(not b>5))

