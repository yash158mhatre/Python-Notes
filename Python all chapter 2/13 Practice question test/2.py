# Python program to find the largest number in a list

# List of numbers
n = [12, 45, 78, 23, 56]

# Initialize 'b' to store the largest number (starting with 0)
b = 0  

# Loop through all elements in the list
for i in range(0, 5):  
    a = n[i]  # Assign the current element to 'a'
    
    # Check if 'a' is greater than 'b' (current largest number)
    if a > b:  
        b = a  # Update 'b' with the new largest number

# Print the largest number found in the list
print(b)  
