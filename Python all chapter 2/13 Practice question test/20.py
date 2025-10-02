# Given list
a = [6, 11, 3, 27, 9]
b=0
c=0
# (a) Print numbers which are divisible by 3
for i in a:
    if i%3==0:
        print(i)
# (b) Count how many numbers are greater than 5 and less than 15
for i in a:
    if i>5 and i<15:
        b+=1
print(b,"\n")

