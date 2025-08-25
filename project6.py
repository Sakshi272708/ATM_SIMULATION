#ATM SIMULATION
def atm_stimulation():
    money=1000
    password="sakshi27"
    while True:
        print("1.check balance")
        print("2.withdraw money")
        print("3.deposite money")
        print("4.exist")
        user_pass =input("enter password")
        if user_pass== password:
            print("coorect password")
        else:
            print("invalid password try again")
            break
        user=int(input("enter choice"))
        if (user==1):
            print("your balance is",money)
        elif(user==2):
            amount=int(input("enter amount :"))
            if amount<=money:
                print("your withdrwal amount is :",amount)
            else:
                print("not sufficient balance")           
            money-=amount
        elif(user==3):
            amount=int(input("enter deposite amount"))
            money+=amount
        elif(user==4):
            print("thanks for using ATM")
            break
        else:
            print("invalid choice")

atm_stimulation()