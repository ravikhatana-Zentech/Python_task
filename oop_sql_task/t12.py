# Operator Overloading
# Create a Money class and implement +, -, ==, >, and < so two money objects can be compared and calculated.

class Money:
    def __init__(self,amount):
        self.amount = amount
        
    def __add__(self, other):
        return self.amount + other.amount
    
    def __sub__(self, other):
        return self.amount - other.amount
    
    def __eq__(self, other):
        return self.amount == other.amount
    
    def __lt__(self, other):
        return self.amount<other.amount
    
    def __gt__(self, other):
        return self.amount>other.amount
    
    

# instance of Mony class :

m1 = Money(1000)
m2 = Money(1800)

print(f"m1 = {m1.amount} and m2 = {m2.amount}")
print("\nAdding mony :")
print(m1+m2)

print("\nsubtract mony")
print(m2-m1)

print("\ncomparing objects:")
print(m1==m2)
print(m1<m2)
print(m1>m2) 
        