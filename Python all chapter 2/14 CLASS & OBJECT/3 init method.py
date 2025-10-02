class Player:
    age=25 
    weight=60
    height=5.5
    # dunder method which is automatically call
    def __init__(self):#these fuction directly call with class 
        # it does not reqire to call seperately
        print("these funtion call dirctly with class")
    def score(self):
        print(self.age,self.weight)
    
Ram=Player()