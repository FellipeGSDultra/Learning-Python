# Now, we will see how to use encapsulation in Python...
# And how to use the the "@property" decorator to create getter and setter methods.

class BankAccount:
    def __init__ (self, balance):
        self._balance = balance
        # We use the "_" before the attribute name to indicate that...
        # ...it is a private attribute.

    @property # If we don't use this, the value will not be acessible, becuse it is a private attribute.
    def balance(self):
        # This is a getter method for the balance attribute.
        return self._balance
    
     # In general, "property" makes the private variable "_balance"...
     # ... acessible as a public attribute "balance".
     # Creating the possibility of verification before sisplaying, changing...
     # ... or deleting the value of the private variable "_balance".

    @balance.setter
    def balance(self, value):

        # This is a setter method for the balance attribute.
        if value < 0:
            print("Balance cannot be negative.")
        else:
            self._balance += value
         # In this case, we are setting the new balance for the ...
         # ... private variable "_balance".
         # But first, we validate the value to ensure that it is allowed.

    @balance.deleter
    def balance(self):
        # This is a deleter method for the balance attribute.
        self._balance = -1
         # In this case, we are deleting the private variable "_balance".
         # After this, when we use "del", in instances of the...
         # ... BankAccount class, the balance will be set to -1...
         # ... indicating that it has been deleted.

# Creating an instance of the BankAccount class.

account1 = BankAccount(1000)
print(account1.balance)
account1.balance = 500
print(account1.balance)
account1.balance = -100
print(account1.balance)
del account1.balance
print(account1.balance)