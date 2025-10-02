def greatest(a, b, c):
    if a >= b and a >= c:
        print(f"{a} is the greatest number")
    elif b >= a and b >= c:
        print(f"{b} is the greatest number")
    else:
        print(f"{c} is the greatest number")

# Test cases
greatest(55, 74, 68)   # Output: 74 is the greatest number
greatest(10, 10, 5)    # Output: 10 is the greatest number
greatest(8, 8, 8)      # Output: 8 is the greatest number
