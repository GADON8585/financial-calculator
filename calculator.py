def option():
    while True:
        choice = input("[1.Compound interest 2.Saving money 3.Exit]\nChoose your program: ")
        if choice not in ["1","2","3"]:
            print("Please choose only 1,2,3")
        elif choice == "3":
            break
        elif choice == "1":
            interest()
        elif choice == "2":
            saving()
        else:
            pass

def interest():
    while True:
        try:
            initial_money = float(input("Enter your initial money: "))
            rate = float(input("Enter your interest rate(percent): "))
            year = int(input("Enter your year goal: "))
            if year < 0 or initial_money < 0 or rate <0:
                print("Please enter money,year,and rate more than 0.")
                continue
            rate = (100+rate)/100
        except ValueError:
            print("Please enter only number.")
        else:
            for i in range(1,year+1):
                total = (initial_money*((rate)**i))
                print(f"Your total amount of money after {i} years are {total:.2f} Bath.")
            break

def saving():
    while True: 
        try:
            money = float(input("Enter your money goal: "))
            year = float(input("Enter your year goal: "))
            if year < 0 or money < 0:
                print("Please enter money and year more than 0.")
                continue
            month = year*12
            monthly_saving = money/month
        except ValueError:
            print("Please enter only number.")
        except ZeroDivisionError:
            print("Year cannot be zero.")
        else:
            print(f"You can collect {money} Bath in {year} years by saving {monthly_saving} Bath per month.")
            break

option()