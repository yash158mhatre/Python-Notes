class animal:
    def __init__(self):
        print("Animals are very sensitive")
class pet (animal):
    def __init__(self):
        super().__init__()  # call animal's constructor
        print("Pets are loyal ")
class dog (pet):
    def __init__(self):
        super().__init__()  # call pet's constructor
        print("Dogs are very active")

object=dog()
print(object)