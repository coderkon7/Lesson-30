class class1():
    __privateVar = 34
    def __init__(self):
        self
    def __privMeth(self):
        print("This is a private method")
    
    def __hello(self):
        print("Private variable:", class1.__privateVar)

obj1 = class1()
obj1.__hello()
obj1.__privMeth()