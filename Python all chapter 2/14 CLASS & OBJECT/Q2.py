class employee:
    Company="TATA"
    def __init__(self,name,branch,launguage):
        self.name=name
        self.branch=branch
        self.launguage=launguage

p=employee("Ram","electrical","python",)
print(p.name,p.branch,p.launguage)