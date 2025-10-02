class older:
    def on(self,a):
        self.a=a
        n=int(input("Enter the no: "))
        print(f"{a} and {n}")
    def wow(self,A):
        self.A=A
        o=int(input("Enter the no: "))
        print(f"{A} and {o}")

class elder(older):
    def ok(self,b):
        self.b=b
        m=int(input("Enter the no: "))
        print(f"{b} and {m}")
    

object=elder()  
print(object.on(65),object.ok(80),object.wow(75)) 

