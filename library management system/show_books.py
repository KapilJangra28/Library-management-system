from utils import *

def show_book():
    print("--- BOOKS ---")
    for k in books:
        print(f"{k} : {books[k]}")

def issued():
    print("--- ISSUED BOOKS ---")
    for k in issued_books:
        print(f"ID {k} : {issued_books[k]}")