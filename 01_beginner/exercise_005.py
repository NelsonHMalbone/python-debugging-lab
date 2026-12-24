# scenerio
"""
Scenario: You're building a small order calculator for an online store. 
It needs to calculate an order subtotal, apply a discount, and return the final price.
"""
# results
"""
"""
# what we're practicing
"""
Pay attention to:
- Function definitions
- Parameters and arguments
- return statements
- Variable names
- How values move between functions
"""
#struggling parts
"""
"""

# Exercise 005 – Order Calculator
def calculate_subtotal(quantity, price):
    subtotal = quantity * price
    return subtotal


def apply_discount(subtotal, discount):
    discount_amount = subtotal * discount
    final_price = subtotal - discount_amount
    return final_price # so this is showing wrong with an added "s"


quantity = 4
price = 19.99
discount = 0.10

subtotal = calculate_subtotal(quantity, price)
final_price = apply_discount(subtotal, discount)

print("Order Summary")
print("Subtotal:", subtotal)
print("Discount:", discount * 100, "%")
print("Final Price:", round(final_price, 2))