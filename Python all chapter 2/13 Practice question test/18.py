# Given list
a = [5, 12, 8, 20, 3]
c=0
e=0

# (a) Print the sum of all numbers
for i in range (0,5):
    b=a[i]
    c+=b
print(c)    
# (b) Print how many numbers are greater than 10
for i in range (0,5):
    b=a[i]
    if b>10:
        e+=1
print(e)
# (c) Function to find and return the largest number
d=0
for i in range (0,5):
    b=a[i]
    if d<b:
        d=b
print(d,"is the largest no")