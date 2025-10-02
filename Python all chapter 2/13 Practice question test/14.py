# Program to remove duplicates from the list and keep only unique values
n = [2, 3, 4, 2, 5, 3, 6, 4]  # Original list with duplicates
a = []  # New list to store unique values

for i in range(0, 8):  # Loop through each element
    b = n[i]  # Get the current element
    if b not in a:  # If it's not already in the new list
        a.append(b)  # Add it to the new list

print(a)  # Output: [2, 3, 4, 5, 6]
