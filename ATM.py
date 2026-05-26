balance=0
transaction=[]
def display_balance():
    print("Current balance:Rs.",balance)
def deposit():
    global balance
    amount=float(input("Enter amount to deposit:"))
    if amount>0:
        balance=balance+amount
        transaction.append("Deposited:Rs."+str(amount))
        print("Rs.",amount,"Deposited succesfully")
    else:
        print("Invalid input.")
def withdraw():
    global balance
    amount=float(input("Enter amount to withdraw."))
    if amount<=0:
        print("Invalid amount.")
    elif amount>balance:
        
        print("Insufficient balance.")

    else:
        balance=balance-amount
        transaction.append("Withdrawn Rs."+str(amount))
        print("Rs.",amount,"Withdrawn succesfully.")
        
def show_statement():
    print("Transaction statement:")
    if len(transaction)==0:
        print("No transactions yet.")

    else:
        for t in transaction:
            print("-",t)
    print("Available balance:",balance)
while True:
    print("****ATM Menu****")
    print("1.Display Balance.")
    print("2.Deposit Money.")
    print("3.Withdraw Money.")
    print("4.Transaction Statement.")
    print("5.Exit")
    choice=input("Enter a number to choose:")
    if choice=='1':
        display_balance()
    elif choice=='2':
        deposit()
    elif choice =='3':
        withdraw()
    elif choice =='4':
        show_statement()
    elif choice=='5':
        print("Thank you for using LAXMI CHITT FUND")
        break
    else:
        print("Invalid input.")