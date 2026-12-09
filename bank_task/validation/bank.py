
# validation and system


from accounts.account import account  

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
                if account.password == password:
                    print("* login successfully *")
                    return account_number
                else:
                    print("please enter valid password or account number.")
        # else:
        #     print("please enter valid account number")

    def debit(self,account_number):
        # account_number = input("enter account number")
        amount = float(input("enter amount to debit :"))
        for account in self.list_of_account:
            if account.account_number == account_number:
                if account.ballance > amount:
                    deb = account.debit(amount)
                    if deb:
                        self.bal_in_bank -= amount
                    else:
                        print("* server error *")
                else:
                    print("* insufisunt amount *")
                

    def credit(self,account_number):
        # account_number = input("enter account number")
        amount = float(input("enter amount to credit :"))
        for account in self.list_of_account:
            if account.account_number == account_number:
                cre = account.credit(amount)
                if cre:
                    self.bal_in_bank += amount
                else:
                    print("* server Error *")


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
        print(f"your account No is : * {self.acc_No} *")
        self.acc_No+=1
        print("* account created successfully. *")


    def transfer_money(self,sender):
        amount = float(input("enter amount to debit : "))
        receiver_account = int(input("enter receiver's account number : "))

        for send_account in self.list_of_account:
            if send_account.account_number == sender:
                for recive_account in self.list_of_account:
                    if recive_account.account_number == receiver_account:
                        if send_account.debit(amount) and recive_account.credit(amount):
                            print("* transection done successfully. *")
                            return
                else:
                    print("* please enter valid receiver's account number *")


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
                else:
                    amount = float(input("enter loan amount :"))
                    if amount <= self.bal_in_bank:
                        for account in self.list_of_account:
                            if account.account_number == acc:
                                ln = account.take_loan(amount)
                                if ln:
                                    print("* loan amount is credited on your account *")
                    else:
                        print("* insufisunt loan amount *")


    def pay_loan(self,acc):
        for account in self.list_of_account:
            if account.account_number == acc:
                if account.number_of_emi <= 0 :
                    print("*no loan is pending *")
                    return
                if account.ballance > account.remained_loan: 
                    deb = account.pay_loan()
                    if deb:
                        print("*Loan paid successfully*")
                    else:
                        print("*Loan is not paid any server error*")
                else:
                    print("* insufisunt ballance in account *")
        


    def pay_emi(self,account_number):   
        for account in self.list_of_account:
            if account.account_number == account_number:
                if account.number_of_emi <= 0 :
                    print("*no EMI is pending *")
                    return
                if account.ballance > account.amount_of_emi: 
                    deb = account.debit(account.amount_of_emi)
                    if deb:
                        account.number_of_emi -=1
                        account.remained_loan -= account.amount_of_emi
                        print("*EMI paid successfully*")
                    else:
                        print("*EMI is not paid*")
                else:
                    print("* insufisunt ballance in account *")
                


    def show_loan_detail(self,account_number):
         for account in self.list_of_account:
            if account.account_number == account_number:
                account.show_loan_details()

                



    
                        
          
                            