# Scenerio
"""
You're given a small Python script from another developer. The script is supposed to calculate an employee's weekly earnings and display a summary.

Unfortunately, the script isn't working correctly. Your job is to investigate and fix it.

Result Below

EMPLOYEE PAY SUMMARY
Alex

Hours worked
40

Hourly rate
$18.00

Regular pay
$720.00

Overtime pay
$0.00

Total weekly pay
$720.00
"""

# Employee Weekly Earnings Calculator

employee_name = "Alex"
hours_worked = 40 #hours_worked = "40" og before fix
hourly_rate = 18

regular_pay = hours_worked * hourly_rate
overtime_pay = 0

if hours_worked > 40: 
    overtime_hours = hours_worked - 40
    overtime_pay = overtime_hours * hourly_rate * 1.5

total_pay = regular_pay + overtime_pay

print("Employee:", employee_name) #print("Employee:", employe_name) the variable employee is spelled wrong
print("Hours Worked:", hours_worked)
print("Hourly Rate: $", hourly_rate)
print("Regular Pay: $", regular_pay)
print("Overtime Pay: $", overtime_pay)
print("Total Weekly Pay: $", total_pay)

