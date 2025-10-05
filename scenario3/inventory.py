# inventory.py

INVENTORY = {}  # Dictionary to store books and their quantity

def add_book(title, quantity):
    INVENTORY[title] = quantity
    print(f"Added {title} with {quantity} copies.")

def remove_book(title):
    if title in INVENTORY:
        del INVENTORY[title]
        print(f"Removed {title} from inventory.")
    else:
        print("Book not found.")

def display_inventory():
    print("\nCurrent Inventory:")
    if not INVENTORY:
        print("No books right now.")
    else:
        for title, qty in INVENTORY.items():
            print(f"{title} - {qty} copies")
