# facorial (1)=1
# facorial (2)=2x1
# facorial (3)=3x2x1
# facorial (4)=4x3x2x1
# facorial (5)=5x4x3x2x1
# facorial (n)=nx(n-1)x(n-2)x..........x2x1
#  or
# facorial (n)=n x fatorial of (n-1)

def factorial():
    n=int(input("Enter the no: "))
    if (n==1 or n==0):
        return 1
    return n*factorial(n-1) 
factorial()
