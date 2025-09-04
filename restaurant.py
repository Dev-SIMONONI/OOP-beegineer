"""
TASK: Create a RestaurantOrder class.

Requirements:
1. Store orders in a dictionary (item → quantity).
2. Provide a method to add items to the order.
3. Provide a method to remove items from the order.
4. Provide a method to calculate the total bill (use a price list dictionary).
5. Provide a method to show the current order.

Example Usage:
    prices = {"Pizza": 2000, "Burger": 1500, "Drink": 500}
    order = RestaurantOrder(prices)
    order.add_item("Pizza", 2)
    order.add_item("Drink", 3)
    print(order.calculate_total())  # 5500
"""

class Orders:
     order= {"rice":2}
     prices = {"rice":500, "beans":400, "noddles": 700, "meat":200}

    
     def addOrder(self, name, quantity):
          for food in self.order:
               if food == name:
                    self.order[name] += quantity
                    return self.order
               else:
                    self.order[name] = quantity
                    return self.order

     def cancel_order(self, name):
          for food in self.order:
               if food == name:
                    print(f"delete {name} from the food orders")
                    del self.order[name]
                    return self.order

                    return self.order

     def total_price(self):
          for food in self.order:
               total = 0
               price_each = self.order[food] * self.prices[food]
               total += price_each
           
               return f"total expense is {total} naria"
     

     def all_orders(self):
          return self.order


food_order = Orders()
print(food_order.all_orders())
