# ByteBites class scaffolds
# Customer: stores customer name and purchase history
# FoodItem: stores item name, price, category, and popularity rating
# Menu: stores a collection of FoodItem objects
# Order: stores selected FoodItem objects and calculates total cost
from typing import List, Optional


class Customer:
    def __init__(self, name: str, purchase_history: Optional[List["Order"]] = None):
        self.name = name
        self.purchase_history = purchase_history or []

    def add_purchase(self, order: "Order") -> None:
        self.purchase_history.append(order)

    def get_purchase_history(self) -> List["Order"]:
        return self.purchase_history


class FoodItem:
    def __init__(self, name: str, price: float, category: str, popularity_rating: int):
        self.name = name
        self.price = price
        self.category = category
        self.popularity_rating = popularity_rating


class Menu:
    def __init__(self, items: Optional[List["FoodItem"]] = None):
        self.items = items or []

    def filter_by_category(self, category: str) -> List["FoodItem"]:
        return [item for item in self.items if item.category == category]


class Order:
    def __init__(self, items: Optional[List["FoodItem"]] = None):
        self.items = items or []

    def total_cost(self) -> float:
        return sum(item.price for item in self.items)