#ATM SIMULATION
def atm_stimulation():
    money=1000
    password="sakshi27"

    attempts = 3

    while attempts > 0:
        user_pass = input("enter password: ")
        if user_pass == password:
            print("correct password\n")
            break
        else:
            attempts -= 1
            print("invalid password")
    if attempts==0:
        print("too many attempts. Exiting....")
        return
    while True:
        print("1.check balance")
        print("2.withdraw money")
        print("3.deposite money")
        print("4.exist")
        if (user==1):
            print("your balance is",money)
        elif user == 2:
            amount = int(input("enter amount: "))
                if amount <= money:
                    money -= amount
                    print("your withdrawal amount is:", amount)
                else:
                    print("Insufficient balance")
        elif(user==3):
            amount=int(input("enter deposite amount"))
            money+=amount
        elif(user==4):
            print("thanks for using ATM")
            break
        else:
            print("invalid choice")

atm_stimulation()
