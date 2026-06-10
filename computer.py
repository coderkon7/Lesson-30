class computer():
    def __init__(self):
        self.__max_price = 1000
    
    def sell(self):
        print("Max price:", self.__max_price)
    
    def setMaxPrice(self, max_price):
        self.__max_price = max_price
        print("Max price set to: ", self.__max_price)
    

laptop = computer()
laptop.sell()
laptop.setMaxPrice(1200)
laptop.sell()
laptop.setMaxPrice(1300)
laptop.sell()