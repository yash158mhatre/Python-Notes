def countdown(n):
    if n == 0:  # Base case: Stop when n reaches 0
        return  
    print(n)  # Print current number
    countdown(n - 1)  # Recursive call with n-1

countdown(5)
# first the n=5 since the base conditionis not true the print function 
# prints the 5 
# count function call itself as count(n-1) means for 4 
# 
# this condition is repeat the base condition is not complete.