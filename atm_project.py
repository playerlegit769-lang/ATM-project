def check_balance():
    f=open("balance.txt","r")
    balance=int(f.read())
    f.close()
    print("current balance: ",balance)

def deposit():
    f1=open("balance.txt","r")
    balance=int(f1.read())
    f1.close()
           
    f2=open("balance.txt","w")
    amount=int(input("enter the amount"))
    balance=amount+balance
    balance=str(balance)
    f2.write(balance)
    f2.close()


def withrawal():
    f3=open("balance.txt","r")
    balance=int(f3.read())
    amount=int(input("enter the amount"))
    if amount<=balance:
        balance=balance-amount
        f4=open("balance.txt","w")
        f4.write(str(balance))
        f4.close()
        print("withrawal succesfull")
    else:
        print("insufficient balance")

password="1234"
attempts=0
while True:


    pin=input("enter your atm pin")
    if pin == password:
        print("welcome to atm")
        while True:
            print("enter 1 for balance check")
            print("enter 2 for deposit")
            print("enter 3 for withrawal")

            choice=input("enter chocice")
            if choice=="1":
                check_balance()

            elif choice=="2":
                deposit()
                 
            elif choice=="3":
                withrawal()

    else:
        attempts=attempts=+1
        print("incorrect pin")
    if attempts==3:
        print("limit reached")
    


        


                 
              

    



           
           






