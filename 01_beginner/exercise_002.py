# scenario
"""
You're working with a small retail company's sales reporting script. The program is supposed to calculate the total revenue from several products and display a sales summary.

Another developer wrote the script, but something isn't right.

Result 
Retail Sales Summary

Product
Wireless Mouse

Quantity
5

Unit price
$24.99

Subtotal
$124.95

Discount
$10.00

Final total
$114.95
"""

# Retail Sales Calculator

product = "Wireless Mouse"
quantity = 5
unit_price = float(24.99)
# og unit_price = "24.99" needs to be float 

subtotal = quantity * unit_price

discount = 10

final_total = subtotal - discount

print("Product:", product)
print("Quantity:", quantity)
print("Unit Price: $", unit_price)
print("Subtotal: $", round(subtotal, 2)) # print("Subtotal: $", subtotal)
print("Discount: $", discount)
print("Final Total: $", round(final_total, 2)) #print("Final Total: $", final_total)
# place in round() method with a ,2 the total will go from this 124.94999999999999 to 124.95