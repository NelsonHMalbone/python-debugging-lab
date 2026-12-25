# scenerio
"""
Exercise 006 – Conditional Logic and Boolean Values
you're building an employee bonus eligibility calculator. 
The company awards bonuses based on employee performance and years of service.

"""
# results
"""
Employee	Bonus eligible
John	Yes
Sarah	No
Mike	No
Emily	Yes
"""
# what we're practicing
"""
- if and else statements.
- Boolean conditions (and, or).
- Variable names.
- Function return values.
- Nested dictionaries and loops.
"""
#struggling parts
"""
"""

def check_bonus(performance_score, years_employed):

    if performance_score >= 80 and years_employed >= 2:
        eligible = "Yes"
    else:
        eligible = "No"

    return eligibility


employees = {
    "John": {"performance": 90, "years": 4},
    "Sarah": {"performance": 75, "years": 5},
    "Mike": {"performance": 85, "years": 1},
    "Emily": {"performance": 95, "years": 3}
}

print("Employee Bonus Report")
print("---------------------")

for employee in employees:
    performance = employees[employee]["performance"]
    years = employees[employee]["years"]

    bonus = check_bonus(performance, years)

    print(employee, "- Bonus Eligible:", bonus)