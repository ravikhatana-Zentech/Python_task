# Inheritance + Polymorphism
# Create Payment with CreditCardPayment, UPIPayment, and PayPalPayment. Each implements pay() differently. 
# Call pay() without checking the concrete type.

class Payment:
    
    def pay(self,amount):
        print(f"{amount} paid successfully.")
        
class CreditCardPayment(Payment):
    def pay(self,amount):
        print(f"payment of amount {amount} done successfully using Credit Card.")
        
class UPIPayment(Payment):
    def pay(self,amount):
        print(f"payment of amount {amount} done successfully using UPI payment")
        
class PayPalPayment(Payment):
    def pay(self,amount):
        print(f"payment of amount {amount} done successfully using Pay Pal Payment")
        
p1 = CreditCardPayment()
p2 = UPIPayment()
p3 = PayPalPayment()

p1.pay(1000)
p2.pay(2000)
p3.pay(3000)