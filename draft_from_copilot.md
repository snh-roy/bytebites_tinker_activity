# Draft UML Diagram from Copilot

```mermaid
classDiagram
    class Customer {
        +String name
        +List<Transaction> purchaseHistory
    }
    class FoodItem {
        +String name
        +float price
        +String category
        +int popularityRating
    }
    class Menu {
        +List<FoodItem> items
        +filterByCategory(String category)
    }
    class Transaction {
        +List<FoodItem> items
        +float totalCost
        +calculateTotal()
    }

    Customer "1" -- "0..*" Transaction : makes
    Transaction "1" -- "1..*" FoodItem : contains
    Menu "1" -- "0..*" FoodItem : manages
```
