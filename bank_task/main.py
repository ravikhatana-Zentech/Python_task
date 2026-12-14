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


from validation.bank import Bank
b1 = Bank()
# acc = ""
print("note : *if you haven't  account then please create account first*")
while True :
    print("======================================================================================================================")
    print("what you want : \n1.Create account \n2.login to system \n3. back :")
    op1 = input("enter number according your choice :")
    if op1 == "1":
        print("======================================================================================================================")
        b1.create_account()
    elif op1 == "2":
        acc_name = b1.login()
        acc = acc_name["acc"]
        name = acc_name["name"]
        
        if acc:
            b1.show_account_info(acc)
            b1.show_loan_detail(acc)
            print("======================================================================================================================")
            while True:
                print(f"what you want Mr./Mrs.*{name}* : \n1.withdraw amount in account \n2.Add amount from account \n3.show transaction history of your account \n4.transfer amount from your account \n5.show account info  \n6.loan section \n7.profile update \n8.logout :  ")
                op2 = input("enter number according your choice :")
                print("======================================================================================================================")

                if op2 == "1":
                    b1.debit(acc)
                    b1.show_account_info(acc)
                    b1.show_loan_detail(acc)
                elif op2 == "2":
                    b1.credit(acc)
                    b1.show_account_info(acc)
                    b1.show_loan_detail(acc)
                elif op2 == "3":
                    b1.show_transection(acc) 
                    b1.show_account_info(acc)  
                    b1.show_loan_detail(acc) 
                elif op2 == "4":
                    b1.transfer_money(acc)
                    b1.show_account_info(acc)
                    b1.show_loan_detail(acc)
                elif op2 == "5":
                    b1.show_account_info(acc)
                    b1.show_loan_detail(acc)
                    
                elif op2 == "6":
                    while True:
                        print("======================================================================================================================")
                        print("what you want: \n1.take loan \n2.pay EMI of current loan \n3.show currant loan Details \n4.pay currant Loan \n5.show loan history \n6.Back : ")
                        loan_option = input("enter number according your choice :")
                        print("======================================================================================================================")
                        if loan_option == "1":
                            b1.take_loan(acc)
                            b1.show_account_info(acc)
                            b1.show_loan_detail(acc)
                        elif loan_option == "2":
                            b1.pay_emi(acc)
                            b1.show_account_info(acc)
                            b1.show_loan_detail(acc)
                        elif loan_option == "3":
                            b1.show_loan_detail(acc)
                            b1.show_account_info(acc)   

                        elif loan_option == "4":
                            b1.pay_loan(acc)
                            b1.show_account_info(acc)
                            b1.show_loan_detail(acc)
                        elif loan_option == "5":
                            b1.show_loan_history(acc)
                            b1.show_account_info(acc)
                            b1.show_loan_detail(acc)
                        elif loan_option == "6":
                            b1.show_account_info(acc)
                            b1.show_loan_detail(acc)
                            break
                        else:   
                            print("*please enter valid number.*")
                        print("======================================================================================================================")
                        
                elif op2 == "7":
                    b1.update_profile(acc)
                    b1.show_account_info(acc)
                elif op2 == "8":
                    b1.show_account_info(acc)
                    break
                else:
                    print("*please enter valid number.*")
                print("======================================================================================================================")
            
    elif op1 == "3":

        break

    else:
        print("*please enter valid number.*")

