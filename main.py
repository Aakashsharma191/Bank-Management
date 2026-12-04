import json
import random
import string
class Bank:
    database = "data.json"
    data = []  #Dummy Data

    with open("data.json","r") as fs:
        data = json.loads(fs.read())

    @classmethod
    def __update(cls):
        with open("data.json","w") as fs:
            fs.write(json.dumps(cls.data))
    @classmethod
    def __generate_account(cls):
        digit = random.choices(string.digits, k=3)
        alpha = random.choices(string.ascii_letters, k=2)
        special = random.choices("@#$%^&*!", k=1)
        all = digit + alpha + special

        random.shuffle(all)
        return "".join(all)

    

    def CreateAccount(self):
        info = {
            "name" : input("Enter your name: "),
            "age" : int(input("Enter your age: ")),
            "Phone" : int(input("Enter your Number: ")),
            "email" : input("Enter your email id : "),
            "pin" : int(input("Entr your Pin :")),
            "accountNo." : Bank.__generate_account(),
            "balance" : 0

        }
        if info["age"] < 18 or len(str(info["pin"])) != 4:
            print("Bank Account canot be Created....")
        else:
            print("Bank Account has Been Created Successfully....")
            for key , value in info.items():
                print(f"{key} : {value}")
            Bank.data.append(info)
            Bank.__update()

    def DepositeMoney(self):
        accountno = input("Enter your Account number: ")
        pin = int(input("Enter your pin: "))

        user = [i for i in Bank.data if i ["accountNo."] == accountno and i["pin"] == pin]

        if user == False:
            print("User does not exists..")
        else:
            amount = int(input("Enter your ammount to deposit: "))
            if amount > 10000 or amount < 0:
                print("Sorry thr amount is too much to deposit")
            else:
                user[0]["balance"] += amount
                Bank.__update()
                print("Bank Deposite sucessfully......")

    def WithdrawMoney(self):
        accountno = input("Enter your Account number: ")
        pin = int(input("Enter your pin: "))

        user = [i for i in Bank.data if i ["accountNo."] == accountno and i["pin"] == pin]

        if user == False:
            print("User does not exists..")
        else:
            amount = int(input("Enter your ammount to deposit: "))
            if user[0]["balance"]<amount:
                print("insufficent Balance")
            else:
                user[0]["balance"] -= amount
                Bank.__update()
                print("Amount Withdrw sucessfully......")

    def Show_Details(self):
        accountno = input("Enter your Account number: ")
        pin = int(input("Enter your pin: "))
        user = []
        for i in Bank.data:
            if i ["accountNo."] == accountno and i ["pin"] == pin:
                user.append(i)
        else:
            print("No such user exists...")

        for key, value in user[0].items():
            print(f"{key} : {value}")


    def UpdateDetails(self):
        accountno = input("Enter your Account number: ")
        pin = int(input("Enter your pin: "))
        user = []
        for i in Bank.data:
            if i ["accountNo."] == accountno and i ["pin"] == pin:
                user.append(i)
            if user == []:
                print("No such user exists...")
            else:
                print("You cannot change your Account number and balance")
                print("FIll the details for change or leave it empty if no change.")

                new_info ={
                    "name" : input("enter your new name: "),
                    "age" : input("enter your age: "),
                    "email" : input("enter your upadate email: "),
                    "pin" : input("enter your new pin: "),
                    "Phone" : input("enter your number: ")

                }
                if new_info["name"] == "":
                    new_info["name"] = user[0] ["name"]

                if new_info["age"] == "":
                    new_info["age"] = user[0] ["age"]

                if new_info["email"] == "":
                    new_info["email"] = user[0] ["email"]

                if new_info["pin"] == "":
                    new_info["pin"] = user[0] ["pin"]

                if new_info["phone"] == "":
                    new_info["phone"] = user[0] ["phone"]

                new_info["accounNo."] = user[0]["accountNo."]
                new_info["balance"] = [0]["balance"]

                if type(new_info["age"]) == str:
                    new_info["age"] = int(new_info["age"])

                if type(new_info["pin"]) == str:
                    new_info["pin"] = int(new_info["pin"])

                if type(new_info["contact"]) == str:
                    new_info["contact"] = int(new_info["contact"])

                for i in new_info:
                    if new_info[i] == user[0][i]:
                        continue
                    else:
                        user[0] [i] = new_info[i]

                Bank.__update()
                print("Details Updated successfully....")

                


    def DeletUser(self):
        accountno = input("Enter your Account number: ")
        pin = int(input("Enter your pin: "))
        user = []
        for i in Bank.data:
            if i ["accountNo."] == accountno and i ["pin"] == pin:
                user.append(i)
            if user == False:
                print("No such user exists...")

            else:
                check = input("Do you really want to delete your account (Y/N): ")
                if check == "N" or check == "n":
                    print("Bypasssed")
                else:
                    Bank.data.remove(user[0])
                    print("User deleted Successfully....")
                    Bank.__update()

    


        





    


        


user = Bank()

print("Press 1 for Creating New Bank Account")
print("Press 2 for Deposting Ammount in Bank")
print("Press 3 for Withdew amount in b bank")
print("Press 4 for Show Details  any User")
print("Press 5 for Upadate any user Bank data")
print("Press 6 for Deleteuser any user")

choice = int(input("Enter your choice: "))
if choice == 1:
    user.CreateAccount()
    print(user.data)

if choice == 2:
    user.DepositeMoney()

if choice == 3:
    user.WithdrawMoney()

if choice == 4:
    user.Show_Details()

if choice == 5:
    user.UpdateDetails()

if choice == 6:
    user.DeletUser()


