def countup(n):
    if n == 0:  # Base case: Stop when n reaches 0
        return  
    countup(n - 1)  # Recursive call first (goes deeper)
    print(n)  # Print when returning

countup(5)
# first n is store in stack 
# until the base condition is hit the function call itself for n-1
# and every time it store in stack 
# print function not work until base condition is hit since
#the recursion store value in stack it print value in LIFO manner