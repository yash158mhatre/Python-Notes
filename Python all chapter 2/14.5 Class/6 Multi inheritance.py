class diploma:
    a=55
class enggineering(diploma):
    b=85
class Mtech(enggineering):
    A=75

object1=diploma()
print(object1.a)

object2=enggineering()
print(object2.a,object2.b)

object3=Mtech()
print(object3.a,object3.b,object3.A)


