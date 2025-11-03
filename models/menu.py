import json
import time
from models.order import Order
from random import random

class Menu:
    file_path = "data/menu_items.json"
    
    def __init__(self):
        print("Menu loading..")
        time.sleep(2)
        print("Menu Loaded Successfully.")
        self.show_menu()
    
    def add_menu_item(self, item_number, item_name, price , status = "UpComing"):
        with open(Menu.file_path,"r") as file:
            data=json.load(file)
        data.update({str(item_number):{
            "item_name":item_name,
            "price": price,
            "status": status
        }})
        with open(Menu.file_path,"w") as file:
            json.dump(data, file , indent=4)
        print("Item successfully added.")

    
    def show_menu(self):
        with open(Menu.file_path,"r") as file:
            menu_items = json.load(file)
            print("Menu Items".center(30,"-"))
            for item in menu_items.items():
                print(item[0],").")
                print("  Item Name:\t"+item[1]["item_name"])
                print("  Price :\t"+str(item[1]["price"]))
                print("-"*30)

    def get_or_confirm_item(self,id):
        with open(Menu.file_path,"r") as file:
            data = json.load(file)
            item_found = False
            for item in data.items():
                if id == item[0]:
                    item_found=True
                    return data[item[0]]
        return None

if __name__ == "__main__":
    mn = Menu()
    mn.add_menu_item(102,"Buger",300)