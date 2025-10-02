# in recursion function called itself 
# recursion is use the function repetedly
# loops is use to repeat the block of code 
# recursion is use to repeat the function
# f(n) = n x f(n-1) == recurence relation 
# the one function is depens on other function 
# example: 
def no(n):
    if (n<=-1):
       return
    no(n-2)
    # print(n)
    
no(5)
# The call stack is a special data structure that stores information
# about the active functions in a program, keeping track of each
# function call and its local variables until they return.
