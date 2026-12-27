from models import Book, Member, Magazine, DVD
book = Book("Python 101",1,"A. Rao")
magazine=Magazine("Python 102",2,"Issuer1")
dvd=DVD("Python 103",3,20)  # TODO: create one Magazine and one DVD
print(book.describe())
print(magazine.describe())
print(dvd.describe())
alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)
sam = Member("Sam", 103,max_items=4)
# 1. Borrowing with error handling
try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
    bob.borrow(book)  # should fail: already borrowed
except ValueError as e:
    print("Could not borrow:", e)
# 2. TODO: trigger the borrow-limit error and the not-borrowed error, catching each

try:
    sam.borrow(magazine)
    sam.borrow(dvd)
    sam.borrow(Book("Python 104", 4, "Itachi"))
    sam.borrow(Magazine("Python 105",6,"Issuer2"))
    sam.borrow(Magazine("Python 106",7,"Issuer3"))
except ValueError as e:
    print("Borrow limit error:", e)

try:
    bob.return_item(dvd)
except ValueError as e:
    print("Return error:", e)

try:
    fee = sam.return_item(magazine, days_late=3)
    print("Sam returned:", magazine.describe())
    print("Late fee: Rs", fee)
except ValueError as e:
    print("Return error:", e)

# Encapsulation
try:
    print(book.__available)
except AttributeError as e:
    print("Private access error:", e)
print("Book Availability:", book.is_available())

# 3. Polymorphism: one loop, no type checks
items = [book,magazine,dvd]  # TODO: add the magazine and the DVD
for item in items:
        print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))
# 4. Class attribute shared by all objects
print("Total items created:", Book.total_items)


