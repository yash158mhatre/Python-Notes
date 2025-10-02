# Given list
n = [3, 7, 12, -5, 9, -2, 6]

# Loop through the list
for i in n:
    if i < 0:  # Check if the number is negative
        print(f"The first negative number is {i}")
        break  # Exit the loop once we find the first negative number
