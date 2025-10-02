# Python program to check if a list is a palindrome

# Given list
n = [1, 2, 3, 2, 1]  

# Initialize an empty list to store the reversed elements
b = []  

# Loop through the list in reverse order
for i in range(4, -1, -1):  # Iterates from index 4 down to 0
    a = n[i]  # Get the element at index 'i'
    b.append(a)  # Append it to the new list

# Check if the reversed list is equal to the original list
if b == n:
    print("Yes, it is a palindrome")   
else:
    print("No, it is not a palindrome")  
