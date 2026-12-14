# account transaction logic 

class account():

    def __init__(self,account_holder,account_number,ballance,password,list_of_transection = None):
        self.account_holder = account_holder
        self.account_number = account_number
        self.ballance = ballance
        self.password = password
        self.list_of_transection = [] 
        self.loan = 0
        self.number_of_emi = 0
        self.amount_of_emi = 0
        self.remained_loan = 0 
        self.interest = 0 
        self.loan_no = 0
        self.list_of_loan = []
        # self.list_of_op = []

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

    def take_loan(self,amount,year):
        self.loan_no+=1
        self.ballance+=amount
        self.remained_loan += (amount+((amount*7*year)/100))
        self.number_of_emi += 12*year
        self.amount_of_emi += (self.remained_loan/self.number_of_emi)
        self.loan = amount
        self.interest = ((amount*7*year)/100)
        self.list_of_transection.append({"loan taken" : amount})
        self.list_of_loan.append({"loan No" : self.loan_no, "loan amount": self.loan})
        return True

    def pay_loan(self):
        # print(f"total remaining loan amount :{self.remained_loan}")
        self.ballance -= self.remained_loan
        self.loan = 0
        self.number_of_emi = 0
        self.amount_of_emi = 0
        self.list_of_transection.append({"loan paid" : self.remained_loan})
        self.remained_loan = 0 
        self.interest = 0
        return True


    def show_loan_details(self):
        if self.remained_loan == 0:
            print("* no pending loan is available *")
        else:
            print(f"total loan amount : {self.loan}")
            print(f"loan interest amount: {self.interest}")
            print(f"interest rat par year : 7% ")
            print(f"total loan amount + interest amount : {self.loan+self.interest}")
            print(f"total remaining amount :{self.remained_loan}")
            print(f"total number of emi pending : {self.number_of_emi}")
            # print(f"total number of emi : {self.year}")
            print(f"amount of one EMI : {self.amount_of_emi}")

