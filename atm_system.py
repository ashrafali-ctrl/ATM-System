#ATM SYSTEM
#AUTHOR: Shaik Ashraf Ali
#I BUILD AN ATM SYSTEM USING PYTHON TO PRACTICE MY PYTHON SKILLS. IT IS MY OWN PROJECT. I DIDN'T TAKE ANY HELP FROM ANYONE. I DID IT MYSELF. 
#I HOPE YOU LIKE IT.
import random
print("To use this ATM system, please create an account ")
u_name=input("Create username : ".title())
print("Click 1 to enter PIN")
print("Click 2 to Generate PIN")
while True:
    u_choice=int(input("Enter your choice: ".title()))
    if u_choice==1:
        u_pin=input("Create a 4-digit PIN : ".title())
        size=len(u_pin)
        if size<4:
            print("PIN is very short, so PIN get extended")
            if size==1:
                mix=str(0)+str(0)+str(0)
            elif size==2:
                mix=str(0)+str(0)
            elif size==3:
                mix=str(0)
            u_pin=u_pin + mix
        print(f"This is your PIN: {u_pin}")
        print("Don't forget your PIN Till the transaction is complete, Hope you understand")
        break
    elif u_choice==2:
        u_pin=random.randint(1001,9999)
        print(f"This is your PIN : {u_pin}")
        break
    else:
        print("----------Invalid choice, please try Again----------")
print("To do transactions, you must need to deposite amount".title())
amount=int(input("Enter Amount to Deposite : ".title()))
print(f"Total Balance in your Account = ₹ {amount}")
print("now you are entering into transaction phase".upper())
print("click 1 to withdraw cash".title())
print("click 2 to deposite cash in your account".title())
print("click 3 to check balance".title())
print("click 4 to end all your transactions".title())
while True:
    u_choice=int(input("Enter your Choice: ".title()))
    if u_choice==1:
        print("---Withdraw Section---")
        print("to withdraw money you must enter pin".upper())
        u_pin1=int(input("Enter PIN : ".title()))
        if u_pin==u_pin1:
            withdraw=int(input("Enter Amount to Withdraw : ₹ ".title()))
            if withdraw>amount:
                print("insufficient amount to withdraw".title())
            else:
                amount=amount-withdraw
                print(f"₹ {withdraw} is Successfully Withdrawn")
                print("transaction successfull".upper())
        else:
            print("---incorrent pin---".upper())
    elif u_choice==2:
        print("---Deposite Section---")
        print("to deposite amount you must enter pin".upper())
        u_pin1=int(input("Enter PIN : ".title()))
        if u_pin==u_pin1:
            deposite=int(input("Enter amount to deposite : ₹ ".title()))
            amount=amount+deposite
            print("Transaction Successfull".upper())
        else: 
            print("---Incorrect PIN---".upper())
    elif u_choice==3:
        print("---balance section---".title())
        print("to see balance in your account, you must enter pin".upper())
        u_pin1=int(input("Enter PIN : ".title()))
        if u_pin==u_pin1:
            print(f"Total amount in your account = ₹ {amount}")
            print("-----successful-----".upper())
        else: 
            print("---incorrect pin---".upper())
    elif u_choice==4:
        break
    else:
        print("----------Invalid Choie----------")
print("Thank You for Using Our ATM....")
print("See you Again, Good bye....")    

#### THANK YOU FOR SEEING OR USING MY PROJECT. ####
#### This project was built as part of my Python learning journey. THANK YOU. ####