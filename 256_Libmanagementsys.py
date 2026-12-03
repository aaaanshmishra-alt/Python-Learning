# CHALLENGE 3: LIBRARY MANAGEMENT SYSTEM
#
# Create a class named Library.
#
# 1. Create class attributes:
#       library_name = "Central Library"
#       total_books = 0
#
# 2. Create a constructor accepting:
#       book_name
#       author
#       price
#
# 3. Store these as instance attributes.
#
# 4. Every time a book object is created,
#    increase total_books by 1.
#
# 5. Create an instance method display_book()
#    that displays:
#       Book name
#       Author
#       Price
#       Library name
#
# 6. Create a class method change_library_name()
#    that updates the library name.
#
# 7. Create a class method get_total_books()
#    that returns the total number of books created.
#
# 8. Create a static method is_valid_price()
#    that returns True if price is greater than zero.
#
# 9. Create three book objects:
#       Python Basics, Author A, 500
#       Java Programming, Author B, 700
#       Data Structures, Author C, 600
#
# 10. Display all three books.
#
# 11. Change the library name to "Jain University Library".
#
# 12. Display all three books again.
#
# 13. Print the total number of books.
#
# 14. Test price validation using:
#       500
#       -100
#
# IMPORTANT:
# Use the appropriate method type for each operation.
# Do not manually pass self or cls.
# Do not copy the Employee program and simply rename
# its variables. Understand and build the logic yourself.

class Library:
    library_name = "Central Library"
    total_books = 0

    def __init__(self, bookname, author, price):
        self.bookname = bookname
        self.author = author
        self.price = price

        Library.total_books += 1


    def display_book(self):
        print("Name of book = ", self.bookname)
        print("Name of author = ", self.author)
        print("Price of the book = " , self.price)

        print("Name of library: ", self.library_name)


    @classmethod
    def change_library_name(cls, new_library_name):
        cls.library_name = new_library_name

    @classmethod
    def get_total_books(cls):
        return cls.total_books


    @staticmethod
    def is_valid_price(price):
        if price > 0:
            return True
        else:
            return False

lib1 = Library("Python Basics", "Author A", 500)
lib2 = Library(" Java programming","Author B", 600 )
lib3 = Library("C","Author c", "900")

lib1.display_book()
lib2.display_book()
lib3.display_book()

Library.change_library_name("Jain University Library")


lib1.display_book()
lib2.display_book()
lib3.display_book()

print("Number of books: ", Library.get_total_books())

print(Library.is_valid_price(500))
print(Library.is_valid_price(-100))





