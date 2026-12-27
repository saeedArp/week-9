class book:
    def __init__(self,author, price):
        self.author = author
        self.price = price

    def get_info (self):
        return f"author : {self.author} , price : {self.price}"



author = input("enter writer name::")
price = float(input("enter price of yhe book::"))

book1 = book(author,price)

print (book1.get_info())


