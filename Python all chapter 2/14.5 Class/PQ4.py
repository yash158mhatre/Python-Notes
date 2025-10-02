class rectangle:
        def __init__(self,length,width):
            self.length=length
            self.width=width
             
        def area(self):
            return(self.length*self.width)
        def perimeter(self):
            return(self.length +self.width)*2
l=int(input("Enter the no: "))   
b=int(input("Enter the no: "))        
object=rectangle(l,b)
print(object.area())
print(object.perimeter())
        