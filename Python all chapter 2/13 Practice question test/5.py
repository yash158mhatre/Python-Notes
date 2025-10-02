# Python program to reverse a list without using the reverse() method

# Original list
n = [1, 2, 3, 4, 5]  

# Initialize an empty list to store reversed elements
b = []  

# Loop through the list in reverse order
for i in range(4, -1, -1):  # Starts from index 4 down to 0
    a = n[i]  # Get the element at index 'i'
    b.append(a)  # Append it to the new list

# Print the reversed list
print("Reversed list:", b)
