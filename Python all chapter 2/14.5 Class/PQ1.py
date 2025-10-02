class Vector:
    def palne(self,a,b):
        self.a=a
        self.b=b
        print(f"{a}i+{b}j")
object1=Vector()

object1.palne(5,6)

class Vectors(Vector):
    def palnes(self,a,b,c):
        self.c=c
        print(f"{a}i+{b}j+{c}k")

object2=Vectors()
object2.palnes(8,7,6)