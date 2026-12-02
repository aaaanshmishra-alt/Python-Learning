# ==========================================
# PHASE 5 - OOP CODING CHALLENGE 3
# EMPLOYEE MANAGEMENT SYSTEM
# ==========================================

# Create a class named Employee.
#
# Requirements:
#
# 1. Create a class attribute:
#    company = "Tech Solutions"
#
# 2. Create a constructor accepting:
#    - name
#    - employee_id
#    - salary
#
# 3. Store these three values as instance attributes.
#
# 4. Create a method named display_details().
#    It should display:
#    Employee Name:
#    Employee ID:
#    Salary:
#    Company:
#
# 5. Create two employee objects:
#
#    Employee 1:
#    Name: Ansh
#    ID: 101
#    Salary: 50000
#
#    Employee 2:
#    Name: Rudra
#    ID: 102
#    Salary: 60000
#
# 6. Display the details of both employees.
#
# 7. Change the company class attribute to:
#    "Advanced Technologies"
#
# 8. Display both employees' details again.
#
# 9. Now create an instance attribute for emp1:
#    emp1.company = "Personal Startup"
#
# 10. Display both employees' details one final time.
#
# IMPORTANT:
# Understand the difference between changing
# Employee.company and changing emp1.company.
# ==========================================
class Employee :

    company = "Tech Solutions"

    def __init__(self, Employee_name,Employee_id, Salary):
        self.Employee_name = Employee_name
        self.Employee_id = Employee_id
        self.Salary = Salary

    def display_details(self):
        print(self.Employee_name,self.Employee_id,self.Salary,self.company )

emp1 = Employee("Ansh", 101, 1000000)
emp2 = Employee("Suraj", 103,2000000)

emp1.display_details()
emp2.display_details()

Employee.company = "Advanced Technologies"
emp1.display_details()
emp2.display_details()

emp1.company = "personal Statrup"

emp1.display_details()
emp2.display_details()

