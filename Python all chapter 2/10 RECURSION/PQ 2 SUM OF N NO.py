def sum(n):
    if n == 0:
        return 0  # Base case: return 0 when n reaches 0
    return n + sum(n - 1)  # Return the sum of n and the recursive result

result = sum(5)
print(result)

sum(5)

# for addition return 0 