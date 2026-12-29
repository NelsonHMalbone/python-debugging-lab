# scenerio
"""
You're building a small sales report generator. It reads sales records from a text file, calculates total revenue, and displays the results.
"""
# results
"""
Expected total revenue: $3,449.78
"""
# what we're practicing
"""
1. Reading files.
2. Using try and except.
3. Understanding strings versus numbers.
4. Returning data from functions.
5. Working with lists inside loops.
"""
#struggling parts
"""
"""

def read_sales(filename):
    sales = []

    try:
        file = open(filename, "r")
        for line in file:
            sales.append(line.strip().split(","))
        return sales

    except FileNotFoundError:
        print("Sales file not found")


def calculate_revenue(sales):
    total_revenue = 0

    for sale in sales:
        
        #product = sale[0]
        quantity = sale[1]
        price = sale[2]
        
        total_revenue += int(quantity) * float(price)

    return total_revenue


sales_data = read_sales("exercise_007_sales.txt")

revenue = calculate_revenue(sales_data)

print("Sales Report")
print("Total Revenue: $", round(revenue, 2))