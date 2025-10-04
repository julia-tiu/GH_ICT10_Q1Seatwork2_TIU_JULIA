# String
restaurant_name = "Steak and Sahimi"
# String
owner_name = "Julia Isabel"

# Integer
year_established = 2014

# Float
popular_item_price = 1500.00  # Price in pesos

# Boolean
has_delivery = False

# List of strings
product_names = ["Tomahawk Steak, Mixed Sahimi, French Fries, Sparkling Water, Coke"]

# Dictionary (key-value pairs)
business_hours = {
    "open": "10:00 AM",
    "close": "11:00 PM"
}

# Dictionary with item-price pairs
menu_prices = {
    "Tomahawk Steak": 1500.00,
    "Mixed Sashimi": 1000.00,
    "French Fries": 300.00,
    "Sparkling Water": 100.00,
    "Coke": 60.00
}

# List of strings
common_allergens = ["Seafood", "Dairy", "Eggs"]

# Float (decimal)
tax_rate = 0.08

print("Welcome to", restaurant_name)
print("Owner:", owner_name)
print("Established in:", year_established)
print("Popular Item: Tomahawk Steak - ₱", popular_item_price)
print("Delivery Available:", "Yes" if has_delivery else "No")
print("Business Hours:", business_hours["open"], "-", business_hours["close"])
print("\nMenu Items:")
for item, price in menu_prices.items():
    print("-", item, "₱", price)
print("\nCommon Allergens:", ", ".join(common_allergens))
print("Tax Rate:", tax_rate * 100, "%")