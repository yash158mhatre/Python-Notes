class Player:# initialisation of class
    age=25  # class atribute
    weight=60
    height=5.5

Ram=Player() # initialisation of object
Ram.sport="kho-kho" # instant attribute
Ram.height=5.6 # updated attribute
print(Ram.height,Ram.sport,Ram.weight,Ram.age)