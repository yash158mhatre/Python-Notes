class cost:
    price=100
    discount=75
    @property
    def CostAfterDiscount(self):
        return (self.price + self.price*(self.discount/100))

object=cost()
print(object.CostAfterDiscount)