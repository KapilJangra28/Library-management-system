from add_books import add_book
from show_books import *
from issue_books import issue_book
from return_books import return_book

def library():
    while True:
        print("\n1. Add Books")
        print("\n2. Show Books")
        print("\n3. Issue Books")
        print("\n4. Return Books")
        print("\n5. Exit")

        choice = input("Enter your choice: ")
        
        if choice.isdigit():
            choice = int(choice)
            if choice == 1:
                add_book()
            elif choice == 2:
                show_book()
                issued()
            elif choice == 3:
                issue_book()
            elif choice == 4:
                return_book()
            elif choice == 5:
                print("Thank You")
                break
            else:
                print("Looks like you discovered a secret option… unfortunately, it doesn’t work 😄 Try again!")
        else:
            print("Oops! This isn’t an English test 😅 Please enter a number.")

library()
