class Point():
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y
    
    def display(self):
        return (f"{self.x} {self.y}")
    

obj = Point(1, 2)
print(obj.display())
print(obj)