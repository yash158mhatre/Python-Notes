class Player:
    age=25 
    weight=60
    height=5.5
    # dunder method which is automatically call
    def __init__(self,name,age,weight):
        self.name=name
        self.age=age
        self.weight=weight

Ram=Player("Ram",25,65)     
print(Ram.name,Ram.age,Ram.weight)  