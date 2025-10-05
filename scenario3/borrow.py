# borrow.py

import inventory  # make sure file is named inventory.py

# List to track borrowed books
BORROWED = []

def borrow_book(title):
    if title in inventory.INVENTORY and inventory.INVENTORY[title] > 0:
        inventory.INVENTORY[title] -= 1
        BORROWED.append(title)
        print(f"{title} has been borrowed.")
    else:
        print("Book is not available.")

def return_book(title):
    if title in BORROWED:
        BORROWED.remove(title)
        inventory.INVENTORY[title] += 1
        print(f"{title} has been returned.")
    else:
        print("This book was not borrowed.")

def show_borrowed():
    print("\nBorrowed Books:")
    if not BORROWED:
        print("No borrowed books.")
    else:
        for book in BORROWED:
            print(book)
