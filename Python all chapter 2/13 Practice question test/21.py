# Given list
a = [12, 7, 5, 19, 21, 3]

# (a) Print all prime numbers from the list
for i in range (0,6):
    b=a[i]
    for j in range (2,b):
        if b%j==0:
            break
        else:
            print(b)
# (b) Count how many numbers are odd and divisible by 3
# (c) Print the third largest number (without using sort())
