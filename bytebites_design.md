## ByteBites UML Class Diagram

```mermaid
classDiagram
    class Customer {
        - name: str
        - purchase_history: list[Order]
        + get_purchase_history(): list[Order]
        + add_purchase(order: Order)
    }

    class FoodItem {
        - name: str
        - price: float
        - category: str
        - popularity_rating: int
    }

    class Menu {
        - items: list[FoodItem]
        + filter_by_category(category: str): list[FoodItem]
    }

    class Order {
        - items: list[FoodItem]
        + total_cost(): float
    }

    Customer "1" o-- "*" Order : purchase_history
    Menu "1" o-- "*" FoodItem : contains
    Order "1" o-- "*" FoodItem : includes
```