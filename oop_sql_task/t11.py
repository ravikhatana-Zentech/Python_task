# Create a Product class and implement str(), repr(), and eq(). Compare two products and display them
# properly.

class Product:
    def __init__(self,Product_name,price):
        self.Product_name = Product_name
        self.price = price
        
    def __str__(self):
        return f"{self.Product_name}, {self.price}"
        
    def __repr__(self):
        return (f"product name is {self.Product_name} and it's price is {self.price}")
        
    def __eq__(self, value):
        return self.Product_name == value.Product_name and self.price == value.price
    
    
# instance of Product class
p1 = Product("mouse",500)
p2 = Product("keyboard",1500)
p3 = Product("mouse",500)


print("print product using str() method :")
print(p1)

print("\nprint product using repr() method :")
print(repr(p1))

print("\ncomparing multiple product :")
print(p1 == p2)
print(p1 == p3)