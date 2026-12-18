# Factory Method
# Create PaymentFactory that returns the appropriate payment object for card, upi, or paypal.


from abc import ABC,abstractmethod


# class of payment methods :


class Payment(ABC):
    @abstractmethod
    def makePayment(self):
        pass
    
class cardPayment(Payment):
    def makePayment(self,amount):
        print(f"payment of Rs {amount} is done by card")
        
        
class upiPayment(Payment):
    def makePayment(self,amount):
        print(f"payment of Rs. {amount} is done using UPI.")
        
class paypalPayment(Payment):
    def makePayment(self,amount):
        print(f"payment of Rs. {amount} is done using Paypal.")


#factory method for multiple payment:   

class PaymentFactory(ABC):
    @abstractmethod
    def createMethod():
        pass 
    
    
class cardFactory(PaymentFactory):
    def createMethod():
        return cardPayment()
    
    
class upiFactory(PaymentFactory):
    def createMethod():
        return upiPayment()      
    
    
class paypalFactory(PaymentFactory):
    def createMethod():
        return paypalPayment()
    
    
    
# create class for users:

class User():
    def __init__(self,Factory:createMethod):
        self.paymentMethod = Factory.createMethod()
        
    def get_method(self):
        return self.paymentMethod
    
    

user1 = User(upiFactory)
user1_method =user1.get_method()
print("payment of first user : ")
user1_method.makePayment(5000)


user2 = User(cardFactory)
user2_method = user2.get_method()
print("\npayment of second user:")
user2_method.makePayment(1000)

user3 = User(paypalFactory)
user3_method = user3.get_method()
print("\npayment of third user :")
user3_method.makePayment(8000)