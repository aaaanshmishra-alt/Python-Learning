# ==========================================
# PHASE 5 - ADVANCED PYTHON
# TOPIC 1: OBJECT-ORIENTED PROGRAMMING
# ==========================================


# 1. What is OOP?
# OOP stands for Object-Oriented Programming.
#
# It is a programming approach in which code
# is organised using classes and objects.
#
# Objects contain:
# - Attributes (data/properties)
# - Methods (functions/behaviours)


# 2. What is a class?
# A class is a blueprint or template used
# to create objects.
#
# Example:
# Car is a class.


# 3. What is an object?
# An object is an instance of a class.
#
# Example:
# BMW, Audi and Mercedes can be objects
# created using the Car class.


# 4. Creating a class

class Student:
    pass

# class keyword is used to create a class.
# Student is the name of the class.
# pass is used as a placeholder when
# we don't want to write code inside it yet.


# 5. Creating an object

student1 = Student()

# Student() creates an object of the Student class.
# student1 stores the reference to that object.


# 6. Creating multiple objects

student1 = Student()
student2 = Student()
student3 = Student()

# Each object is a separate instance of the class.


# 7. Adding attributes to objects

class Student:
    pass

student1 = Student()

student1.name = "Ansh"
student1.age = 20

print(student1.name)
print(student1.age)

# Attributes store information about an object.
# Here, name and age are attributes of student1.


# 8. Creating methods inside a class

class Student:

    def study(self):
        print("Student is studying")

student1 = Student()

student1.study()

# A method is a function defined inside a class.
# self refers to the current object.
# It allows the method to access that object's data.


# 9. Creating attributes and methods together

class Student:

    def display(self):
        print("Student details")

student1 = Student()
student1.name = "Ansh"
student1.age = 20

print(student1.name)
print(student1.age)

student1.display()


# ==========================================
# END OF TOPIC 1 NOTES
# ==========================================