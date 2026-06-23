from models import Customer, FoodItem, Menu, Order

customer = Customer("Bhavika")

burger = FoodItem("Spicy Burger", 8.99, "Entree", 9)
soda = FoodItem("Large Soda", 2.99, "Drinks", 7)

menu = Menu()
menu.items.append(burger)
menu.items.append(soda)

order = Order()
order.items.append(burger)
order.items.append(soda)

customer.add_purchase(order)

print(customer.name)
print(order.total_cost())
print(menu.filter_by_category("Drinks"))
print(len(customer.get_purchase_history()))