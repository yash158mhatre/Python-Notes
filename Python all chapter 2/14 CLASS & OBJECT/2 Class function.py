class Player:
    age=25 
    weight=60
    height=5.5
    def score(self):
        print(self.age,self.weight)
    @staticmethod # it does not required self
    def highscore(): 
        print("Good morning")
Ram=Player()
Ram.score()
print(Player.highscore())