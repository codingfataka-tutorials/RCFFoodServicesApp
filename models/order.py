import json
from datetime import datetime

class Order:
    file_path  = "data/orders.json"
    
    # For Each new order new object will be instantiated
    def __init__(self,item_name, price, quantity = 1, ordered_user=""):
        self.item_name = item_name
        self.price = price
        self.quantity = quantity
        self.ordered_user = ordered_user
        # self.update_orders()

    def update_orders(self, order = None):
        if not order:
            with open(Order.file_path, "r+") as file:
                orders = json.load(file)
            with open(Order.file_path, "w") as file:
                order = {
                    "item_name": self.item_name,
                    "price": self.price,
                    "quantity": self.quantity,
                    "ordered_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                if self.ordered_user:
                    if orders.get(self.ordered_user):
                        orders[self.ordered_user].append(order)
                    else:
                        orders[self.ordered_user] = [order]
                else:
                    print("User msut be logged in to perform this action.")

                json.dump(orders, file, indent=4)
        else:
            if isinstance(order,dict):
                with open(Order.file_path, "r+") as file:
                    orders = json.load(file)
                with open(Order.file_path, "w") as file:
                    order["ordered_time"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    orders[self.ordered_user].append(order)
                    json.dump(orders, file, indent=4)
            else:
                print("Please provide the dictionary object only.")
    
    @staticmethod
    def order_total(orders):
        total = 0
        for order in orders:
            total += (order.price *order.quantity)
        return total


if __name__=="__main__":
    od = Order("Burger", price=300, ordered_user="Ramesh")
    od.update_orders({
        "item_name": "Chicken Buger",
        "price": 200,
        "quantity": 2
    })