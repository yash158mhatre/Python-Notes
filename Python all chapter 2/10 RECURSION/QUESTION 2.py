# in recursion function call itself
# it is the type of function in which fuction 
# called itself with if condition
def repeat(n):
    if (n==0):
        return
    repeat(n-1)
    print(n)
# call for function
repeat (50)
  