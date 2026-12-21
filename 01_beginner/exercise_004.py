# scenerio
"""
You're working on an employee information system. The program stores employee information using Python dictionaries.

It's supposed to retrieve employee details, calculate the average salary, and display an employee report.

Unfortunately, the previous developer left some bugs behind.
"""
# results
"""
Employee Report
Employee	Department	Salary
John	IT	$55,000
Sarah	HR	$62,000
Mike	Sales	$48,000
Emily	Marketing	$58,000
Average salary
$55,750
"""
# what we're practicing
"""
- Creating and accessing dictionaries.
- Understanding key-value pairs.
- Accessing nested dictionaries.
- Using for loops with dictionaries.
- Calculating averages.
- Identifying logic errors.
"""
#struggling parts
"""
print("John's Department:", employees["John"]["department"]["salary"])
TypeError: string indices must be integers, not 'str' this is just like the last exercise we need the += in the for loop

next problem im struggling with is the nested dictionaries trying to combine "John", employees["John"]["department"]["salary"] 
so using a for loop to deal with the nest dictionaries

55000 to 55,000 we need to format with the ${var:,.0f} in it needs to be in a f-statement
"""

# Employee Management System

employees = {
    "John": {
        "department": "IT",
        "salary": 55000
    },
    "Sarah": {
        "department": "HR",
        "salary": 62000
    },
    "Mike": {
        "department": "Sales",
        "salary": 48000
    },
    "Emily": {
        "department": "Marketing",
        "salary": 58000
    }
}

total_salary = 0

print("Employee Report")
print("Employee Department Salary")
for employee in employees:
    employee_department = employees[employee]["department"]
    employee_salary = employees[employee]["salary"]
    total_salary += employees[employee]["salary"]

    print(f"{employee} {employee_department} ${employee_salary:,.0f}")

average_salary = total_salary / len(employees)
print(f"Average Salary: ${average_salary:,.0f}")

# everything gets move to for loop
#print("Employee Report")
#print("----------------")
#print("Employee Department Salary")
#print("John", employee_department, employee_salary) # issue was capital D in the department 
#print("Sarah", employee_department, employee_salary)
#print("Mike", employee_department, employee_salary)
#print("Emily", employee_department, employee_salary)
#print("Average Salary: $", average_salary)