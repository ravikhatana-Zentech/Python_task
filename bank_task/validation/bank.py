import json

from accounts.account import account  

class Bank():
    list_of_account = []
    bal_in_bank = 100000
    acc_No = 1000

    # def __init__(self):
    #     # self.save()
    #     with open("./data/accounts_data.json",'r') as file:
    #         data = json.load(file)

    #     self.list_of_account = []
    #     for acc_data in data["list_of_account"]:
    #         acc= account.__new__(account)
    #         acc.__dict__.update(acc_data)
    #         self.list_of_account.append(acc)
    #     self.bal_in_bank = data["ballance"]
    #     self.acc_No = data["acc_No"]




    # def save(self,acc):
        # data = { "list_of_account" : [vars(acc) for acc in self.list_of_account],"ballance":self.bal_in_bank,"acc_No":self.acc_No}
        # with open("./data/accounts_data.json",'w') as file:
        #     json.dump(data,file)
        # for account in self.list_of_account:
            # if account.account_number == acc:
                # print("----------------------------------------------------")
                # print(f"account details of {acc} :")
                # print(f"account holder name : {account.account_holder}")
		# print(f"account ballance : {account.ballance}")

   
    def login(self):
        if self.acc_No == 1000:
            print("*no account is available please first create account*")
            return {"acc":False,"name":False}
        while True:
            try :
                account_number = float(input("enter account number :"))
                break
            except:
                print("* Please enter valid account number *")

        password = input("enter password :")
        for account in self.list_of_account:
            if account.account_number == account_number:
                if account.password == password:
                    print("* login successfully *")
                    # return_list = [True,account_number,account.account_holder]
                    # return account_number
                    return {"acc":account_number,"name":account.account_holder}
                else:
                    print("* please enter valid account Number or password. *")
                    return {"acc":False,"name":False}
        else:
            print("* please enter valid account number or password*")
            return {"acc":False,"name":False}


    def debit(self,account_number):
        # account_number = input("enter account number")
        while True :
                    inp = input("enter amount for withdraw :")
                    try:
                        amount = float(inp)
                        if amount<=0:
                            print("* please enter valid amount*")
                        else:
                            for account in self.list_of_account:
                                if account.account_number == account_number:
                                    if account.ballance<amount:
                                        print("* insufisunt amount *")
                                        return
                                    cre = account.debit(amount)
                                    if cre:
                                        self.bal_in_bank -= amount
                                        
                                        return
                                    else:
                                        print("* server Error please try later*")
					    
                                        break
                    except:
                        print("* please enter valid amount *")
                        
                    

                

    def credit(self,account_number):
        # account_number = input("enter account number")
        while True :
            
            inp = input("enter amount for add :")
            try:
                amount = float(inp)
                if amount<=0:
                    print("* please enter valid amount*")
                else:
                    for account in self.list_of_account:
                        if account.account_number == account_number:
                            cre = account.credit(amount)
                            if cre:
                                self.bal_in_bank += amount
                                
                                return
                            else:
                                print("* server Error please try later*")
                                break
            except:
                print("* please enter valid amount *")
            
                
            
            
            


    def show_transection(self,account_number):
        for account in self.list_of_account:
            if account.account_number == account_number:
                account.show_transaction()


    def create_account(self):
        while True:
            print("---------------------------------------------")
            account_holder = input("enter account holder Name:").strip()
            if len(account_holder) <= 0:
                print("* name can not be empty *")
                continue
            elif not account_holder.replace(" ","").isalpha():
                print("* name must contains only alphabets *")
            else:
                break  
            

        while True: 
            print("---------------------------------------------")

            inp = input("enter amount for ballance :")
            try:
                ballance = float(inp)
            except:
                print("* please enter valid amount *")
                continue

            if ballance<=0:
                print("* please enter valid amount*")
            else:
                break
                
        while True:
            print("---------------------------------------------")

            password = input("enter password for your account :")
            if len(password)<8:
                print("* password must contain at least 8 charters, one uppercase,one lowercase,one Number and one spacial charter and not contains 'space' *")
                continue
            elif not any(char.isupper() for char in password) :
                print("* password must contain at least 8 charters, one uppercase,one lowercase,one Number and one spacial charter and not contains 'space' *")
                continue
            elif not any(char.islower() for char in password) :
                print("* password must contain at least 8 charters, one uppercase,one lowercase,one Number and one spacial charter and not contains 'space' *")
                continue
            elif not any(char.isdigit() for char in password) :
                print("* password must contain at least 8 charters, one uppercase,one lowercase,one Number and one spacial charter and not contains 'space' *")
                continue
            elif not any(char.isalnum() for char in password) :
                print("* password must contain at least 8 charters, one uppercase,one lowercase,one Number and one spacial charter and not contains 'space' *")
                continue
            elif any(char==" " for char in password):
                print("password must contain at least 8 charters, one uppercase,one lowercase,one Number and one spacial charter and not contains 'space' *")
            else:
                break
        
        acc = account(account_holder,self.acc_No,ballance,password)
        self.list_of_account.append(acc)
        self.bal_in_bank+=ballance
        print(f"your account No is : * {self.acc_No} *")
        self.acc_No+=1
        print("* account created successfully. *")
        


    def transfer_money(self,sender):
        while True:
            
            print("---------------------------------------------")
            inp = input("enter amount for transfer :")

            try:
                amount = float(inp)
            except:
                print("* please enter valid amount *")
                continue
            
            if amount<=0:
                print("* please enter valid amount*")
            else:
                break
        
        while True:
            try:
                receiver_account = float(input("enter receiver's account number : "))
                if receiver_account == sender:
                    print("* enter valid Account Number *")
                else:
                    for send_account in self.list_of_account:
                        if send_account.account_number == sender:
                            for recive_account in self.list_of_account:
                                if recive_account.account_number == receiver_account:
                                    if send_account.debit(amount) and recive_account.credit(amount):
                                        print("* transaction done successfully. *")
                                        
                                        return
                            else:
                                print("* please enter valid receiver's account number transaction failed.*")
                                return

            except:
                print("* please Enter valid account number *")
                continue



    def show_account_info(self,acc):
        for account in self.list_of_account:
            if account.account_number == acc:
                print("----------------------------------")
                print(f"account holder : {account.account_holder}")
                print(f"account Number :{acc}")
                print(f"account ballance : {account.ballance}")

		
		
                        

    def take_loan(self,acc):
        for account in self.list_of_account:
            if account.account_number == acc: 
                if account.number_of_emi > 0:
                    print("*you can not take new loan right now because your EMI of previous loan is pending *")
                    return
                else:
                    while True:
                        print("maximum loan amount limit is 10 lakh INR (10,00,000 /- INR) and interest rat is 7% par year.")
                        inp = input("enter amount for take loan :")

                        try:
                            amount = float(inp)
                            if amount<=0 or amount>1000000:
                                print("*please enter valid amount as par instruction*")
                            else:
                                break
                        except:
                            print("* please enter valid amount *")

                    while True:
                        y = input("enter time duration in year (time duration must be in 1,2,3,4 or 5 year) :")

                        try:
                            year = int(y)
        
                            if year<=0 or year>=5:
                                print("*please enter valid time duration as par instruction*")
                            else:
                                break

                        except:
                            print("* please enter valid time duration *")                    
                        
        

                    if amount <= self.bal_in_bank:
                        for account in self.list_of_account:
                            if account.account_number == acc:
                                ln = account.take_loan(amount,year)
                                print("----------------------------------------------")
                                account.show_loan_details()
                                print("----------------------------------------------")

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
                print(f"Total remaining amount of loan :{account.remained_loan}")
                if account.ballance > account.remained_loan: 
                    while True:
                        ln = input("enter number according your choice \n1. for pay loan \n2. for exit : ")
                        if ln == "1":
                            break
                        elif ln =="2":
                            return
                        else:
                            print("* please enter valid choice *")
                
                    deb = account.pay_loan()
                    if deb:
                        
                        print("*Loan paid successfully*")
                    else:
                        print("*Loan is not paid any server error*")
                else:
                    print("* insufisunt ballance in account for pay loan amount *")
                    
        


    def pay_emi(self,account_number):   
        for account in self.list_of_account:
            if account.account_number == account_number:
                if account.number_of_emi == 0 :
                    print("*no EMI is pending *")
                    return

                print(f"amount of EMI :{account.amount_of_emi}")
                while True:
                    ln = input("enter number according your choice \n1. for pay EMI \n2. for exit : ")
                    if ln == "1":
                        break
                    elif ln =="2":
                        return
                    else:
                        print("* please enter valid choice *")

                if account.ballance > account.amount_of_emi: 
                    deb = account.debit(account.amount_of_emi)
                    if deb:
                        account.number_of_emi -=1
                        account.remained_loan -= account.amount_of_emi
                        
                        print("*EMI paid successfully*")
                        
                    else:
                        print("*EMI is not paid because of server error please try later*")
                        
                else:
                    print("* insufisunt ballance in account for pay EMI *")
                


    def show_loan_detail(self,account_number):
         for account in self.list_of_account:
            if account.account_number == account_number:
                account.show_loan_details()

    def show_loan_history(self,acc):
        for account in self.list_of_account:
            if account.account_number == acc:
                if account.loan_no == 0:
                    print("*no loan is taken yet.*")
                    return
                else:
                    for loan in account.list_of_loan:
                        print(loan)

                
    def update_profile(self,acc):
        for account in self.list_of_account:
            if account.account_number == acc:
                print("----------------------------------")
                print(f"account holder : {account.account_holder}")
                print(f"account Number :{acc}")
                print(f"account ballance : {account.ballance}")
                while True:
                    print("----------------------------------")
                    inp = input("what you want : \n1.Update Name \n2.Update Password \n3.Back : ")
                    if inp == "1":
                        while True:
                            print("---------------------------------------------")
                            name = input("enter account holder Name:").strip()
                            if len(name) <= 0:
                                print("* name can not be empty *")
                                continue
                            elif not name.replace(" ","").isalpha():
                                print("* name must contains only alphabets *")
                            else:
                                account.account_holder = name
				
                                print("* account holder name updated successfully *")
                                break
                    elif inp == "2":
                        old = input("enter old password :")
                        if old == account.password:
                            while True:
                                        print("---------------------------------------------")
                            
                                        newp = input("enter password for your account :")
                                        if len(newp)<8:
                                            print("* password must contain at least 8 charters, one uppercase,one lowercase,one Number and one spacial charter and not contains 'space' *")
                                            continue
                                        elif not any(char.isupper() for char in newp) :
                                            print("* password must contain at least 8 charters, one uppercase,one lowercase,one Number and one spacial charter and not contains 'space' *")
                                            continue
                                        elif not any(char.islower() for char in newp) :
                                            print("* password must contain at least 8 charters, one uppercase,one lowercase,one Number and one spacial charter and not contains 'space' *")
                                            continue
                                        elif not any(char.isdigit() for char in newp) :
                                            print("* password must contain at least 8 charters, one uppercase,one lowercase,one Number and one spacial charter and not contains 'space' *")
                                            continue
                                        elif not any(char.isalnum() for char in newp) :
                                            print("* password must contain at least 8 charters, one uppercase,one lowercase,one Number and one spacial charter and not contains 'space' *")
                                            continue
                                        elif any(char==" " for char in newp):
                                            print("password must contain at least 8 charters, one uppercase,one lowercase,one Number and one spacial charter and not contains 'space' *")
                                        elif old == newp :
                                            print("old password and new password must not be same.")
                                        else:
                                            account.password = newp
					    
                                            print("* account password updated successfully *")
                                            break
                            
                        else:
                            print("* incorrect old password *")

                    elif inp == "3":
                        break
                    
                    else:
                        print("please enter valid choice")



    
                        
          
                            