from utils import books

def add_book():
    book_name = input("Enter book name to add: ").strip().upper()
    qty = int(input("Enter qty : "))

    if book_name in books:
        books[book_name] += qty
        
    else:
        books[book_name] = qty
    print(f"Book - {book_name} added successfully.")