# CHALLENGE 1: BANK ACCOUNT MANAGEMENT
#
# 1. Create a class named BankAccount.
#
# 2. Create a class attribute:
#       bank_name = "State Bank"
#
# 3. Create a constructor that accepts:
#       account_holder
#       balance
#
# 4. Store both values as instance attributes.
#
# 5. Create an instance method named display_account()
#    that displays:
#       Account holder
#       Balance
#       Bank name
#
# 6. Create a class method named change_bank_name()
#    that accepts a new bank name and updates the
#    class attribute.
#
# 7. Create a static method named is_valid_balance()
#    that returns True if balance >= 0.
#    Otherwise, return False.
#
# 8. Create two bank account objects with different
#    names and balances.
#
# 9. Display both accounts.
#
# 10. Change the bank name using the class method.
#
# 11. Display both accounts again.
#
# 12. Test the static method with one valid and one
#     invalid balance.
#
# IMPORTANT:
# Use the correct method type for each operation.
# Do not manually pass self or cls when calling methods.

class BankAccount:

    bank_name = "State Bank"


    def __init__(self, account_holder , balance):
        self.account_holder = account_holder
        self.balance = balance

    def display_account(self):
        print(self.account_holder, self.balance,self.bank_name )

    @classmethod
    def change_bank_name(cls , new_bank_name):
        cls.bank_name = new_bank_name
    @staticmethod
    def is_valid_balance(balance):
        if balance >= 0:
            return True
        else :
            return False
bank1 = BankAccount("Ansh Mishra" , 40000)
bank2 = BankAccount("Raj Mishra" , -1)

bank1.display_account()
bank2.display_account()

BankAccount.change_bank_name("Lund Bank")

bank1.display_account()
bank2.display_account()
    

