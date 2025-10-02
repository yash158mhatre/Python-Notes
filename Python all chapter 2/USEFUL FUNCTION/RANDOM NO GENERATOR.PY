# random is use to generate a radom no 
import random
a=int(input("Enter the no from 1 to 6: ")) 
def game():
    b=random.randint(1,6)
    print(b)
    if(b!=a):
        print("You win")
    else:
        print(f"{a}={b}")    
game()
