# scenerio
"""
You're working with an inventory tracking program. The script stores product names and quantities in lists. It's supposed to display inventory information and calculate the total number of items in stock.

Unfortunately, the previous developer left some bugs behind.
"""
# results
"""
Inventory Report
Product	Quantity
Laptop	10
Keyboard	25
Mouse	40
Monitor	15
Webcam	20
Total inventory
110
"""
# what we're practicing
"""
- Lists and list indexing.
- Understanding how Python counts list positions.
- Accessing the first and last elements.
- Iterating through lists with for loops.
- Accumulating totals.
"""
#struggling parts
"""
struggling on how to add the all the numbers in the list quantities = [10, 25, 40, 15, 20]
so we have to add with the += that basically just adds to exisiting total
"""

# Inventory Management System

products = ["Laptop", "Keyboard", "Mouse", "Monitor", "Webcam"]

quantities = [10, 25, 40, 15, 20] # missing 20 

print("Inventory Report")
print("----------------")

# dont need this at all 
#print("First Product:", products[0])
#print("Last Product:", products[4]) # print("Last Product:", products[5]) its wrong because there is no 5 number there in it based from 0 to 4

total_inventory = 0

for quantity in quantities:
    total_inventory += quantity

# wrong placement
#print("Total Inventory:", total_inventory)

print(products[0], quantities[0]) # the in both need to go hard also neecs to go ex: print("Webcam:", quantities[3]), print("keysboards:", quantities[3])
print(products[1], quantities[1]) # print("Webcam Stock:", quantities[4]) its wrong because there is no 5 number there in it based from 0 to 3
print(products[2], quantities[2]) 
print(products[3], quantities[3])
print(products[4], quantities[4])
print("Total Inventory:", total_inventory) 
