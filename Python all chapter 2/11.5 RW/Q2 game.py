data=open("game file.txt","w")
n=int(input("Enter the no : "))
import random
k=random.randint(1,100)
print(k)
if n>=k :
    data.write(f"{n}>{k}\n new highscore is {n}\n")