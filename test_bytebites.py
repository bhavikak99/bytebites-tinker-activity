from models import Customer, FoodItem, Menu, Order


def test_calculate_total_with_multiple_items():
    burger = FoodItem("Spicy Burger", 8.99, "Entree", 9)
    soda = FoodItem("Large Soda", 2.99, "Drinks", 7)

    order = Order()
    order.items.append(burger)
    order.items.append(soda)

    assert order.total_cost() == 11.98


def test_order_total_is_zero_when_empty():
    order = Order()

    assert order.total_cost() == 0


def test_filter_menu_by_category():
    burger = FoodItem("Spicy Burger", 8.99, "Entree", 9)
    soda = FoodItem("Large Soda", 2.99, "Drinks", 7)
    brownie = FoodItem("Brownie", 3.50, "Desserts", 8)

    menu = Menu()
    menu.items.append(burger)
    menu.items.append(soda)
    menu.items.append(brownie)

    drinks = menu.filter_by_category("Drinks")

    assert len(drinks) == 1
    assert drinks[0].name == "Large Soda"