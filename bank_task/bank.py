# W.A.P. that replicates a complete banking system. User should be able to perform below given tasks.
# Open account
# login using account number and password
# logout
# add/withdraw money
# close account
# transfer amount
# keep track of transactions (all)
# maintain total amount of money that bank has
# take loan from bank at 7% interest rate for a time periode and pay EMIs
# Do this without an external database
# Use a JSON file as database
# Use postgresql as database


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


    def login(self,account_number,password):
        if self.account_number==account_number and self.password == password:
            print("* login successfully. *")
            return True
        else:
            print("* please enter valid account number or password. *")
            return False

    def debit(self,amount):
        if self.ballance >= amount:
            self.ballance -= amount
            print("* amount debited successfully. *")
            self.list_of_transection.append({"debit" : amount})
            return True
        else : 
            print("* please enter valid amount. *")
            return False
    def credit(self,amount):
        self.ballance+=amount
        print("* amount added successfully. *")
        self.list_of_transection.append({"credit" : amount})
        return True
    
    def show_transaction(self):
        for i in self.list_of_transection:
            print(i)

    # def take_loan(self,amount):
    #     self.credit(amount)
    #     self.loan +=(amount+(amount*7/100))





    

class Bank():
    list_of_account=list()
    bal_in_bank = 500000
    acc_No = 1000

    def login(self):
        if self.acc_No == 1000:
            print("*no account is available please first create account*")
            return
        account_number = int(input("enter account number :"))
        password = input("enter password :")
        for account in self.list_of_account:
            if account.account_number == account_number:
                if account.login(account_number,password):
                    return account_number
        else:
            print("please enter valid account number")

    def debit(self,account_number):
        # account_number = input("enter account number")
        amount = float(input("enter amount to debit :"))
        for account in self.list_of_account:
            if account.account_number == account_number:
                deb = account.debit(amount)
                if deb:
                    self.bal_in_bank -= amount
                

    def credit(self,account_number):
        # account_number = input("enter account number")
        amount = float(input("enter amount to credit :"))
        for account in self.list_of_account:
            if account.account_number == account_number:
                cre = account.credit(amount)
                if cre:
                    self.bal_in_bank += amount


    def show_transection(self,account_number):
        for account in self.list_of_account:
            if account.account_number == account_number:
                account.show_transaction()


    def create_account(self):
        account_holder = input("enter account holder Name:")
         
        ballance = float(input("enter ballance amount :"))
        password = input("enter password for your account :")
        acc = account(account_holder,self.acc_No,ballance,password)
        self.list_of_account.append(acc)
        self.bal_in_bank+=ballance
        print(f"your account No is : {self.acc_No}")
        self.acc_No+=1
        print("account created successfully.")


    def transfer_money(self,sender):
        amount = float(input("enter amount to debit"))
        receiver_account = input("enter receiver's account number: ")

        for send_account in self.list_of_account:
            if send_account.account_number == sender:
                for recive_account in self.list_of_account:
                    if recive_account.account_number == receiver_account:
                        if send_account.debit(amount) and recive_account.credit(amount):
                            print("transection done successfully.")


    def show_account_info(self,acc):
        for account in self.list_of_account:
            if account.account_number == acc:
                print("----------------------------------")
                print(f"account holder : {account.account_holder}")
                print(f"ballance : {account.ballance}")
                # print(f"ballance in bank :{self.bal_in_bank}")
                        

    def take_loan(self,acc):
        for account in self.list_of_account:
            if account.account_number == acc: 
                if account.number_of_emi > 0:
                    print("*you can not take new loan right now because your EMI of previous loan is pending *")
                    return
                
        amount = float(input("enter loan amount :"))
        if amount <= self.bal_in_bank:
            for account in self.list_of_account:
                if account.account_number == acc:
                    cre = account.credit(amount)
                    if cre:
                        print("* loan amount is credited on your account *")
                        account.loan += (amount+(amount*7/100))
                        account.number_of_emi += 12
                        account.amount_of_emi += (account.loan/12)
                        account.remained_loan = account.loan

        else:
            print("* insufisunt loan amount *")

    def pay_emi(self,account_number):
         
        for account in self.list_of_account:
            if account.account_number == account_number:
                if account.number_of_emi <= 0 :
                    print("*no EMI is pending *")
                    return 
                deb = account.debit(account.amount_of_emi)
                if deb:
                    account.number_of_emi -=1
                    account.remained_loan -= account.amount_of_emi
                    print("*EMI paid successfully*")
                else:
                    print("*EMI is not paid*")

    def show_loan_detail(self,account_number):
         for account in self.list_of_account:
            if account.account_number == account_number:
                print(f"total loan amount : {account.loan}")
                print(f"remaining loan amount : {account.remained_loan}")
                print(f"total number of emi pending : {account.number_of_emi}")
                print(f"amount of one EMI : {account.amount_of_emi}")



    
                        
          
                            