class name:
    def __init__(self,age,weight):
        self.age=age
        self.weight=weight
        pass
    def ok(self,height):
        self.height=height
    def on(self,launguage):
        self.launguage=launguage
    @staticmethod
    def call(a,b):
        print(a+b)
object1=name(55,75)
print(object1.age,object1.weight)
object2=name(55,75)
object1.ok(180)
print(object1.height)

object3=name(55,85)
object3.on("python")
print(object3.launguage)

name.call(44,46)