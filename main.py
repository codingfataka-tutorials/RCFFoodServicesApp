from models.sessions import Session
from models.menu import Menu
from models.order import Order
import json
from home import Home
def index(session):
    print("Catering Service APP".center(40,"-"))
    print("1.Sign in\n2.Sign up")
    choice = int(input("Choose one option from above list:\t"))
    if 0<choice<3:
        if choice == 2:
            return session.register_user()
        else:
            return session.sing_in() 
    else:
        print("Choose correct option 1 or 2 only")
        return index()

    
if __name__=="__main__":
    session = Session()
    if index(session) == "Successfully Registered.":
        session.sing_in()
    menu = Menu()
    home = Home(session.logged_user(),menu)
    option = input("Do you want to order:(Y/N)")
    if option in "Yy":
        print("Amazing , Go ahead..")
        selected_items = []
        while True:
            item_no = input("Enter the item number:")
            item = menu.get_or_confirm_item(item_no)
            if item:
                quantity = int(input("Enter the quantity:"))
                order = Order(item["item_name"], item["price"], quantity = quantity, ordered_user= session.logged_user().get("username"))
                selected_items.append(order)
            else:
                print("Item Not Available ,Choose the correct one .!")
            add_one_more = input("Do you want to order anything else:(Y/N):")
            if add_one_more not in "Yy":
                if selected_items:
                    total = Order.order_total(selected_items)
                    print("Your Order total:\t",total,"Rs/- only")
                    print("Thank You for Your Order , It will be serving soon..!!")
                    home.index()
                else:
                    print("Thank You Using the App.")
                break
        