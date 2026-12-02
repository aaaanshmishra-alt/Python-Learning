# ==========================================
# PHASE 5 - OOP CODING CHALLENGE 1
# STUDENT MANAGEMENT SYSTEM
# ==========================================

# Create a class named Student.
#
# Requirements:
#
# 1. Create a constructor using __init__().
#
# 2. Accept three parameters:
#    - name
#    - age
#    - course
#
# 3. Store all three values as object attributes
#    using self.
#
# 4. Create a method named display_details().
#
# 5. The method should display:
#    Student Name:
#    Student Age:
#    Student Course:
#
# 6. Create TWO different student objects.
#
# 7. Assign different information to both objects.
#
# 8. Call display_details() for both objects.
#
# Expected behaviour:
# Both students' details should be displayed
# separately with their correct information.
#
# IMPORTANT:
# Do not copy an existing solution.
# Write the complete program independently.
# ==========================================

class Student:

    def __init__(self , name , age , course):
        self.name = name
        self.age = age
        self.course = course

    def display_details(self):
        print(self.name, self.age, self.course)

Student1 = Student("Ansh" , 19 , "Btech")
Student2 = Student("Rudra" , 20 , "Aiml")

Student1.display_details()
Student2.display_details()



