# Python program to count occurrences of each element in a list

n = [1, 2, 2, 3, 4, 4, 4, 5]  # Given list

# Loop through numbers from 1 to 5 (as per the given range)
for i in range(1, 6):  
    # Count occurrences of 'i' in the list and print the result
    print(i, "occurs this", n.count(i), "times in list")
