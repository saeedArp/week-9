class shoppenigCart : 
    def __init__(self):
        self.items = []

    def add_item (self,name,price):
        self.items.append(price)

    def calulate_total (self):
        return sum(self.items)

    
cart = shoppenigCart()

while True:
    name = input("enter product name ::")
    price = float( input("enter product price ::"))

    cart.add_item(name,price)

    q = input("do you have a nuder product? (y/n)  ::")

    if q == "y":
        continue
    else:
        break

print("total price :: " , cart.calulate_total())

        