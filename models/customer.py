import json

class Customer:
    
    def __init__(self,user_name , password):
        self.username = user_name
        self.password = password

    def user_detials(self):
        print("User Profile".center(30,"-"))
        print("Username:\t",self.username)
        print("Password:\t",self.password)
        self.my_orders()
        
    
    def get_orders(self):
        with open("data/orders.json") as file:
            orders = json.load(file)
            return orders[self.username] if orders.get(self.username) else ""

    def my_orders(self):
        orders = self.get_orders()
        if orders :
            print("My Orders".center(30,"-"))
            for order in orders:
                print("item_no:",order["item_no"])
                print("\t| item_name:",order["item_name"])
                print("\t| price:",order["price"])
                print("\t| quantity:",order["quantity"])
                print("\t| Order Total:",order["price"]*order["quantity"],"Rs /-")
                print("-".center(30,"-"))
        else:
            print("\t- You do not have any orders at t his moment.!")
    
    def my_cart(self):
        # implement your logic here ..to get the interested items before direclty booking the order.
        pass

cs = Customer("Ramesh","1234")
cs.user_detials()

