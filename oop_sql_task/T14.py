# Abstract Base Class
# Create an abstract Notification class with send(). Implement EmailNotification, SMSNotification, and PushNotification.

from abc import ABC, abstractmethod

class Notification(ABC):
    @abstractmethod
    def send(self,msg):
        pass
    
class EmailNotification(Notification):
    def send(self,msg):
        print(f"email notification : {msg}")
        
class SMSNotification(Notification):
    def send(self, msg):
        print(f"SMS Notification :{msg}")
        
class PushNotification(Notification):
    def send(self, msg):
        print(f"Push Notification :{msg}")
        
        
# instance of Notification:
n1 = EmailNotification()
n2 = SMSNotification()
n3 = PushNotification()

# send notifications:
print("all notification :")
n1.send("joining letter send.")
n2.send("1000 rs. credited in your account.")
n3.send("mobile charged 100%")