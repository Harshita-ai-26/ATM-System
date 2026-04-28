balance = 0
transaction = []

def deposit():
    global balance
    while True: 
        money = input("Enter amount to deposit:")
        if money.isdigit() and int(money) > 0:
            money = int(money)
            balance += money
            transaction.append(f"Deposited: {money} Rs")
            print(money, 'Rs added')
            break      
        print("Invalid Input!") 

def withdraw():
    global balance
    while True:  
        money = input("Enter amount to withdraw:")
        if not money.isdigit() or int(money) <= 0:
            print("Invalid Input!") 
            continue
        money = int(money)
        if balance >= money:
            balance -= money
            transaction.append(f"Withdrew: {money} Rs")
            print(money, 'Rs withdrawn')
            break
        print("Insufficient Balance") 

def display():
    print("Total Balance:", balance)

def transactions():
    print("Transaction History:")
    if not transaction:
        print("No transactions yet")
    for i in transaction:
        print(i)

actions = [None, deposit, withdraw, display, transactions]

while True:
    print("___Welcome to our Services___:\n1.Deposit cash\n2.Withdraw cash\n3.Display balance\n4.Transactions\n5.Exit")
    choice=input("Press the number next to your preferred option:")
    if not choice.isdigit() or int(choice) < 1 or int(choice) > 5:
        print("Invalid Choice!")
        continue
    choice = int(choice) 
    if choice == 5:
        print("Hope you had a nice experience")
        break  
    actions[choice]()






        
