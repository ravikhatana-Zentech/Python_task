# account transaction logic 

class account():
    def __init__(self,account_holder,account_number,ballance,password):
        self.account_holder = account_holder
        self.account_number = account_number
        self.ballance = ballance
        self.password = password
        self.list_of_transection = list()
        self.loan = 0
        self.number_of_emi = 0
        self.amount_of_emi = 0
        self.remained_loan = 0 

    def debit(self,amount):
        self.ballance -= amount
        print("* amount debited successfully. *")
        self.list_of_transection.append({"debit" : amount})
        return True
        
    def credit(self,amount):
        self.ballance+=amount
        print("* amount added successfully. *")
        self.list_of_transection.append({"credit" : amount})
        return True
    
    def show_transaction(self):
        if len(self.list_of_transection)==0:
            print("* no transaction is available *")
        else:
            for i in self.list_of_transection:
                print(i)

    def take_loan(self,amount):
        self.ballance+=amount
        self.loan += (amount+(amount*7/100))
        self.number_of_emi += 12
        self.amount_of_emi += (self.loan/12)
        self.remained_loan = self.loan
        self.list_of_transection.append({"loan taken" : amount})
        return True

    def pay_loan(self):
        self.ballance -= self.remained_loan
        self.loan = 0
        self.number_of_emi = 0
        self.amount_of_emi = 0
        self.list_of_transection.append({"loan paid" : self.remained_loan})
        self.remained_loan = 0 
        return True


    def show_loan_details(self):
        if self.remained_loan == 0:
            print("* no pending loan is available *")
        else:
            print(f"total loan amount : {self.loan}")
            print(f"remaining loan amount : {self.remained_loan}")
            print(f"total number of emi pending : {self.number_of_emi}")
            print(f"amount of one EMI : {self.amount_of_emi}")