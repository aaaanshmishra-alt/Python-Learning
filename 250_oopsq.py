# ==========================================
# PHASE 5 - OOP CODING CHALLENGE 2
# MOBILE INVENTORY SYSTEM
# ==========================================

# Create a class named Mobile.
#
# Requirements:
#
# 1. Create a constructor accepting:
#    - brand
#    - model
#    - price
#
# 2. Store these values using self.
#
# 3. Create a method named apply_discount().
#    It should accept a discount percentage.
#
# 4. Calculate the discounted price and update
#    the object's price.
#
# 5. Create another method named display_details().
#    It should display brand, model and current price.
#
# 6. Create two mobile objects:
#
#    Mobile 1:
#    Brand: Apple
#    Model: iPhone 15
#    Price: 60000
#
#    Mobile 2:
#    Brand: Samsung
#    Model: S24
#    Price: 55000
#
# 7. Apply a 10% discount to Mobile 1.
#
# 8. Apply a 20% discount to Mobile 2.
#
# 9. Display both objects' details.
#
# IMPORTANT:
# Update the price of the object itself.
# Do not just print the discounted price.
# ==========================================

class Mobile:

    def __init__(self , brand , model , price):
        self.brand = brand
        self.model = model
        self.price = price

    def apply_discount(self, discount):
       self.price = self.price - (self.price * discount / 100)    


    def display_details(self):
        print("Brand: " , self.brand)
        print("Model: " , self.model)
        print("Cost: " , self.price)
    


mob1 = Mobile("samsung","S24",55000)
mob2 = Mobile("Apple","iPhone 15",60000)

mob1.apply_discount(10)
mob2.apply_discount(20)

mob1.display_details()
mob2.display_details()



