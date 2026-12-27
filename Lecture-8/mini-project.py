balance = 0 
MENU = """================================
        ATM MACHINE
================================
1. Check Balance
2. Deposit Money
3. Withdraw Money
4. Exit
================================"""
while True: 
    print(MENU)
    choice = int(input("Enter your choice: "))
    match choice: 
        case 1: 
            print(f"Current Balance: ${balance}")
        case 2: 
            amount = int(input("Enter deposit amount: "))
            if amount < 0: 
                print("Invalid amount...")
            else: 
                balance += amount 
                print(f"${amount} deposited succesfully...")
        case 3: 
            amount = int(input("Enter withdrawal amount: "))
            if amount < 0: 
                print("Invalid amount...")
            elif amount > balance: 
                print("Insufficient funds..")
            else: 
                print("Please collect the cash!")
                balance -= amount 
        case 4: 
            print("Thank you for using our ATM :)")
            print("Have a nice day ;)")
            break 