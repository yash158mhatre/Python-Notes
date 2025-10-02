def sum_n(n):
    if n == 0:  # Base case: Sum of 0 numbers is 0
        return 0
    return n + sum_n(n - 1)  # Add current number to sum of (n-1) numbers

print(sum_n(5))  # Output: 15 (5+4+3+2+1)
