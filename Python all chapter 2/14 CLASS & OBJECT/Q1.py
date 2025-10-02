class calculator:
    
    def __init__(self,a,b,c):
        self.a=a
        self.b=b
        self.c=c
        if c==1:
            print(a+b)
        elif c==2:
            print(a-b)
        elif c==3:
            print(a*b)
        elif c==4:
            print(a%b)
        elif c>4 or c<0:
            print("wrong option")

calculator(5,6,3)
          