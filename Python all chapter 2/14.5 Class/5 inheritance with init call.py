class older:
    def __init__(self,a):
        self.a=a
        print(f"these is no {a}")
    def ok(self,b):
        self.b=b
        print(f"these is no {b}")
class elder(older):
    def on(self,m):
        self.m=m
        print(f"these is no {m}")

object=elder(55)
object.ok(65)
object.on(75)