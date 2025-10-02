# Python program to count the number of even and odd numbers in a list

# List of numbers
n = [12, 7, 9, 14, 21, 36]

# Initialize counters for even and odd numbers
e = 0  # Counter for even numbers
o = 0  # Counter for odd numbers

# Loop through each element in the list
for i in range(0, 6):  # Iterates through indices 0 to 5 (all elements)
    a = n[i]  # Get the current element
    
    if a % 2 == 0:  # Check if the number is even
        e += 1  # Increment even counter
    else:  
        o += 1  # Increment odd counter    

# Print the count of even and odd numbers
print(e, "are the number of even numbers in the list")  
print(o, "are the number of odd numbers in the list")  
