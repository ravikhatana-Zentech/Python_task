# Encapsulation & Properties Create a BankAccount class 
# where balance cannot be directly changed to a negative value. Use @property to validate it.

class BankAccount:
    def __init__(self,name):
        self.name = name 
        self._ballance = 1000

    def add(self,amount):
        self._ballance += amount

    def withdraw(self,amount):
        if amount<self._ballance:
            print("insufficient amount")
        else:
            self._ballance -= amount
    @property
    def Value(self):
        print("getting value ...")
        if self._ballance<0:
            print("invalid ballance")
        else:
            return self._ballance



    ballance = property(Value)


acc = BankAccount("Ravi Khatana")
print(f"account holder name : {acc.name}")

print(f"account balance : {acc.Value}")


