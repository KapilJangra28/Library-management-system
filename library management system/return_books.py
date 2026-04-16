from utils import books, issued_books

def return_book():
    id=int(input("Enter student id: "))
    book=input("Enter the book to return: ").strip().upper()
    if id in issued_books and book in issued_books[id]:
        issued_books[id].remove(book)
        if book in books:
            books[book]+=1
        else:
            books[book]=1
        
        if len (issued_books[id])==1:
            del issued_books[id]
        print("book returned")
    else:
        print("According to our records, this book was not issued from our library.")

