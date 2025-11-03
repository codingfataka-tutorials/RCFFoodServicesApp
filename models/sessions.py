import json
from datetime import datetime

class Session:
    def __init__(self):
        self.current_user = None

    def add_user_to_session_data(self,user):
        with open("data/session_data.json","r") as file:
            session_users = json.load(file)
        session_users.append(user)
        with open("data/session_data.json","w") as file:
            json.dump(session_users,file,indent=4)
        
    def sing_in(self):
        print("Sign In Form".center(30,"-"))
        username = input("Enter your username:\n")
        password = input("Enter your password\n")
        with open("data/customers_data.json","r") as customer_data:
            users = json.load(customer_data)
            if users:
                user_status =False
                for user_details in users:
                    if user_details["username"] == username and user_details["password"] == password:
                        user_status = True
                        user_details["loggin_time"]= datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        user_details["log_out_time"] = None
                        self.add_user_to_session_data(user_details)
                        self.current_user = user_details
                        return "you are successfully logged in..!"
                if not user_status:
                    print("Invalid Credentials!")
                    try_Again = input("Try Again ?(Y/N)")
                    return (self.sing_in() if try_Again in "Yy" else None)
            else:
                print("You do not have an account , Please create new one .!")
                self.register_user()

    def register_user(self):
        print("Registraion Form".center(30,"-"))
        username = input("Enter your name\t:")
        password = input("Enter Your password\t:")
        confirm_password = input("Confirm your password\t:")
        if password == confirm_password:
            submit = input("Are you sure want to register ?:(Y/N)")
            if submit in "Yy":
                with open("data/customers_data.json","r") as file :
                    users = json.load(file)
                with open("data/customers_data.json","w") as file :
                    users.append(
                        {
                            "username":username,
                            "password":password
                        }
                    )
                    json.dump(users, file, indent=4)
                    return "Successfully Registered."
            else:
                return "Successfully Going Back..!"

        else:
            print ("Confirm password is not mathched with original .Try Again")
            return self.register_user()
        
    def logged_user(self):
        return self.current_user

