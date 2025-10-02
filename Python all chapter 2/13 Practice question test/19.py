# Given list
a = [4, 7, 15, 2, 10]
n=0
m=a[0]


# (a) Print only the odd numbers from the list
for i in range (0,5):
    b=a[i]
    if b%2!=0:
        print(b)
# (b) Count how many numbers are less than 6
for j in range (0,5):
    c=a[j]
    if c<6:
        n+=1
print(n)        
# (c) Create a function that returns the smallest number
for i in a:
    if i < m:
        m = i
print(m) 