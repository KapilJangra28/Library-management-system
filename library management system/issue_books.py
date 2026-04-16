from utils import books,issued_books

def issue_book():
    id=int(input("Enter id of student: "))
    student=input("Enter name of student: ")
    book=input("Enter book name to issue:").strip().upper()

    if book not in books or books[book]==0:
        print("We sincerely apologize, sir. The book is currently unavailable.😌")
        return
    
    if id in issued_books:
        if len(issued_books[id])==2:
            print("Only up to two books may be issued at a time. 😋")
            return
        issued_books[id].append(book)
    else:
        issued_books[id]=[student,book]
        books[book]-=1
        if books[book]==0:
            del books[book]
        print("book issued successfully!😃")