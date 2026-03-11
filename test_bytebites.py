from models import Customer, FoodItem, Menu, Transaction
import pytest

# Test file for ByteBites backend models

def test_calculate_total_with_multiple_items():
    """Verify that the total cost is correctly calculated for multiple food items."""
    burger = FoodItem("Spicy Burger", 9.99, "Food", 5)
    soda = FoodItem("Large Soda", 2.50, "Drinks", 3)
    transaction = Transaction([burger, soda])
    assert transaction.compute_total() == 12.49

def test_order_total_is_zero_when_empty():
    """Verify that a transaction with no items has a total cost of 0.0."""
    transaction = Transaction([])
    assert transaction.compute_total() == 0.0

def test_filter_menu_by_category():
    """Verify that filtering returns only items that match the specified category."""
    burger = FoodItem("Spicy Burger", 9.99, "Food", 5)
    soda = FoodItem("Large Soda", 2.50, "Drinks", 3)
    salad = FoodItem("Garden Salad", 7.50, "Food", 4)
    menu = Menu([burger, soda, salad])
    
    food_items = menu.filter_by_category("Food")
    assert len(food_items) == 2
    assert all(item.category == "Food" for item in food_items)
    
    drink_items = menu.filter_by_category("Drinks")
    assert len(drink_items) == 1
    assert drink_items[0].name == "Large Soda"

def test_customer_purchase_history():
    """Verify that transactions are correctly added to a customer's history."""
    customer = Customer("Sneha")
    burger = FoodItem("Spicy Burger", 9.99, "Food", 5)
    transaction = Transaction([burger])
    transaction.compute_total()
    
    customer.purchase_history.append(transaction)
    assert len(customer.purchase_history) == 1
    assert customer.is_real_user() is True
