import inventory
import borrow
import math

def calculate_fine(days):
    return 5 * days + math.pow(days, 2)

def main():
    inventory.add_book("Python 101", 3)
    inventory.add_book("Data Science", 2)

    inventory.display_inventory()

    borrow.borrow_book("Python 101")
    borrow.borrow_book("Data Science")
    borrow.borrow_book("Python 101")

    borrow.show_borrowed()

    inventory.display_inventory()

    borrow.return_book("Python 101")
    borrow.show_borrowed()
    inventory.display_inventory()

    borrowed_upper = [book.upper() for book in borrow.BORROWED]
    print("\nBorrowed in uppercase (List Comprehension):")
    print(borrowed_upper)

    books_with_p = list(filter(lambda x: x.startswith("P"), borrow.BORROWED))
    print("\nBooks starting with 'P' (Lambda + filter):")
    print(books_with_p)

    print("\nFine for 2 days late:", calculate_fine(2))

if __name__ == "__main__":
    main()
