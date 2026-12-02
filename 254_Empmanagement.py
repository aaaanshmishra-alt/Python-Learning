# CHALLENGE 2: EMPLOYEE MANAGEMENT SYSTEM
#
# Create a class named Employee.
#
# 1. Create two class attributes:
#       company = "Google"
#       employee_count = 0
#
# 2. Create a constructor accepting:
#       name
#       salary
#
# 3. Store name and salary as instance attributes.
#
# 4. Every time an employee object is created,
#    increase employee_count by 1.
#
# 5. Create an instance method named display_details()
#    that displays the employee's name, salary and company.
#
# 6. Create a class method named change_company()
#    that changes the company name.
#
# 7. Create a class method named get_employee_count()
#    that returns the total number of employees created.
#
# 8. Create a static method named is_valid_salary()
#    that returns True if salary is greater than zero.
#
# 9. Create three employees:
#       Ansh - 50000
#       Rudra - 60000
#       Raj - 70000
#
# 10. Display all three employees.
#
# 11. Change the company name to "Microsoft".
#
# 12. Display all three employees again.
#
# 13. Print the total employee count.
#
# 14. Test salary validation with:
#       50000
#       -1000
#
# IMPORTANT:
# Use instance methods, class methods and static methods
# appropriately.
#
# Do not manually pass self or cls.
#
# Think carefully about why employee_count belongs
# to the class rather than an individual employee.



class Employee:

    company = "Google"
    employee_count = 0

    def __init__(self, name , salary):
        self.name = name
        self.salary = salary
        Employee.employee_count += 1

    def display_details(self):
        print(self.name, self.salary, self.company)

    @classmethod
    def change_company(cls, new_company):
        cls.company = new_company


    @classmethod
    def get_employee_count(cls):
        return cls.employee_count

    @staticmethod
    def is_valid_salary(salary):
        if salary > 0:
            return True
        else:
            return False

emp1 = Employee("Ansh" , 50000)
emp2 = Employee("Rudra", 6000)
emp3 = Employee("Suraj", 8000)

emp1.display_details()
emp2.display_details()
emp3.display_details()

print(Employee.change_company("Rand group of companies brookfield Bengaluru"))

emp1.display_details()
emp2.display_details()
emp3.display_details()

print("Total employee : ", Employee.get_employee_count())


print(Employee.is_valid_salary(50000))
print(Employee.is_valid_salary(-1000))










        
        



