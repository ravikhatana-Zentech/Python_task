from bank import Bank
b1 = Bank()
# acc = ""

while True :
    print("======================================================================================================================")
    print("what you want : \n1.Create account \n2.login to system \n3. back :")
    op1 = input("enter number according your choice :")
    if op1 == "1":
        print("======================================================================================================================")
        b1.create_account()
    elif op1 == "2":
        acc = b1.login()
        if acc:
            print("======================================================================================================================")
            while True:
                print("what you want: \n1.Debit amount \n2.credit amount \n3.show transaction history \n4.transfer amount \n5.show account info \n6.logout :  \n")
                op2 = input("enter number according your choice :")
                if op2 == "1":
                    b1.debit(acc)
                elif op2 == "2":
                    b1.credit(acc)
                elif op2 == "3":
                    b1.show_transection(acc)    
                elif op2 == "4":
                    b1.transfer_money(acc)
                elif op2 == "5":
                    b1.show_account_info(acc)
                elif op2 == "6":
                    break
                else:
                    print("*please enter valid number.*")
                print("======================================================================================================================")
            
    elif op1 == "3":
        break

    else:
        print("*please enter valid number.*")

