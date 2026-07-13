total_balance = 1000
currect_pin = 1234

pin = int(input("Enter your PIN"))
if pin == currect_pin:
    print("\n Welcome to ATM system")
    print("1 Check your balance")
    print("2 Deposit")
    print("3 Withdraw")
    print("4 Exit")

    choice = int(input("Enter your choice"))

    if choice == 1:
        print("Your balance is",total_balance)

    elif choice == 2:
        amount = int(input("Enter amount to deposit"))
        total_balance += amount
        print("Amount Deposited successfully")
        print("Current balance,",total_balance)
        
    elif choice == 3:
        amount = int(input("Enter amount to Withdraw"))
        if amount <= total_balance:
            total_balance -= amount
            print("Please collect your cash")
            print("current balance",total_balance)
        else:
            print("Insufficient balance")
    elif choice == 4:
        print("Thank you for using ATM")
    else:
        print("invalid choice")
else:
        print("Wrong PIN")