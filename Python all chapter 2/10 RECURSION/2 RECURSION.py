def countup(n):
    if n == 0: 
        return  
    countup(n - 1) 
    return print(n)
# def countup(5):
#     if n == 0: 
#         return  
#     countup(5 - 1) 
#     return print(n)
# def countup(4):
#     if n == 0: .
#         return  
#     countup(4 - 1) 
#     return print(n)
# def countup(3):
#     if n == 0: 
#         return  
#     countup(3 - 1) 
#     return print(n)
# def countup(2):
#     if n == 0: 
#         return  
#     countup(2 - 1) 
#     return print(n)
# def countup(1):
#     if n == 0: 
#         return  
#     countup(1 - 1) 
#     return print(n)
# this process is repeat in reverse order
countup(5) 
 # return is use to stop function and to give return value 
 # if function(1) value is depend on other function (2)
 # after the return  in function(2) the value is give back to function (1)
 # which calls the function (2) and its give the value of function(1)
 # return print f