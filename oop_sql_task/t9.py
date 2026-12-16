# Data Classes : Convert a normal Product class into a Python @dataclass with name, price, and quantity.

from dataclasses import dataclass

@dataclass
class Product:
    name : str
    price : float
    quantity : int


p1 = Product("Mouse",500,5)
p2 = Product("speaker",100,10)

print("details of first product :")
print(p1.name)
print(p1.quantity)
print(p1.quantity)

print("details of second product :")
print(p2.name)
print(p2.quantity)
print(p2.quantity)
