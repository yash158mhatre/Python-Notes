# Program to calculate the sum of elements at even indices
n = [5, 10, 15, 20, 25, 30,85,18,75]  # Given list
a = 0  # Variable to store the sum

for i in range(len(n)):  # Loop through even indices: 0, 2, 4
    if i%2==0:
        b = n[i]  # Get element at even index
        a += b  # Add it to the sum

print(a)  # Output the final sum
