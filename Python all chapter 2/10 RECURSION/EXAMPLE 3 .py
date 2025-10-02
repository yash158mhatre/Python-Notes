def factorial(n):
    if n == 1:  # Base case: Factorial of 1 is 1
        return 1
    return n * factorial(n - 1)  # Multiply n with 
    # factorial of (n-1)

print(factorial(5))  # Output: 120
