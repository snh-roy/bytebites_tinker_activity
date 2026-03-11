"""
ByteBites Backend Models

This file contains the core data structures for the ByteBites application.
The system models the following four entities:

1. Customer: Tracks user identity and purchase history.
2. FoodItem: Represents individual products with price, category, and popularity.
3. Menu: Manages the collection of food items and filtering logic.
4. Transaction: Groups selected items and calculates the total cost.
"""

class FoodItem:
    def __init__(self, name, price, category, popularity_rating):
        self.name = name
        self.price = price
        self.category = category
        self.popularity_rating = popularity_rating

class Customer:
    def __init__(self, name):
        self.name = name
        self.purchase_history = []  # List of Transaction objects

    def is_real_user(self):
        # Placeholder for verification logic
        return len(self.purchase_history) > 0

class Menu:
    def __init__(self, items=None):
        self.items = items if items else []

    def filter_by_category(self, category):
        """Returns a list of items that match the specified category."""
        return [item for item in self.items if item.category.lower() == category.lower()]

    def sort_by_popularity(self, descending=True):
        """Sorts the menu items by their popularity rating."""
        self.items.sort(key=lambda x: x.popularity_rating, reverse=descending)
        return self.items

class Transaction:
    def __init__(self, selected_items=None):
        self.selected_items = selected_items if selected_items else []
        self.total_cost = 0.0

    def compute_total(self):
        """Calculates and returns the total cost of all selected items."""
        self.total_cost = sum(item.price for item in self.selected_items)
        return round(self.total_cost, 2)
