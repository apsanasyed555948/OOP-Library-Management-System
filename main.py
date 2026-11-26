
class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_available = True

    def display_details(self):
        print("Book ID:", self.book_id)
        print("Title:", self.title)
        print("Author:", self.author)
        print("Available:", self.is_available)


# Create a book object
book1 = Book(101, "Python Basics", "John")

book1.display_details()


class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []

    def display_member(self):
        print("Member ID:", self.member_id)
        print("Member Name:", self.name)
        print("Borrowed Books:", self.borrowed_books)
member1 = Member(1, "Afsana")

member1.display_member()

class Library:
    def __init__(self):
        self.books = []
        self.members = []

    def add_book(self, book):
        self.books.append(book)
        print("Book added successfully!")

    def add_member(self, member):
        self.members.append(member)
        print("Member registered successfully!")

    def borrow_book(self, book_id, member_id):
        for book in self.books:
            if book.book_id == book_id:
                if book.is_available:
                    for member in self.members:
                        if member.member_id == member_id:
                            book.is_available = False
                            member.borrowed_books.append(book.title)
                            print("Book borrowed successfully!")
                            return

                    print("Member not found!")
                    return

                print("Book is already borrowed!")
                return

        print("Book not found!")

    def return_book(self, book_id, member_id):
        for book in self.books:
            if book.book_id == book_id:
                for member in self.members:
                    if member.member_id == member_id:
                        if book.title in member.borrowed_books:
                            book.is_available = True
                            member.borrowed_books.remove(book.title)
                            print("Book returned successfully!")
                            return

                    print("This member has not borrowed this book!")
                    return

            print("Member not found!")
            return

    print("Book not found!")

    def display_books(self):
        print("\n----- Library Books -----")

        for book in self.books:
            print("Book ID:", book.book_id)
            print("Title:", book.title)
            print("Author:", book.author)
            print("Available:", book.is_available)
            print("------------------------")

    def display_members(self):
        print("\n----- Library Members -----")

        for member in self.members:
            print("Member ID:", member.member_id)
            print("Member Name:", member.name)
            print("Borrowed Books:", member.borrowed_books)
            print("--------------------------")

library = Library()

library.add_book(book1)
library.add_member(member1)

print("Total Books:", len(library.books))
print("Total Members:", len(library.members))

library.borrow_book(101, 1)

book1.display_details()
member1.display_member()

library.return_book(101, 1)

book1.display_details()
member1.display_member()

library.display_books()

library.display_members()

library = Library()

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Add Member")
    print("3. Display Books")
    print("4. Display Members")
    print("5. Borrow Book")
    print("6. Return Book")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        book_id = int(input("Enter Book ID: "))
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")

        book = Book(book_id, title, author)
        library.add_book(book)

    elif choice == "2":
        member_id = int(input("Enter Member ID: "))
        name = input("Enter Member Name: ")

        member = Member(member_id, name)
        library.add_member(member)

    elif choice == "3":
        library.display_books()

    elif choice == "4":
        library.display_members()

    elif choice == "5":
        book_id = int(input("Enter Book ID: "))
        member_id = int(input("Enter Member ID: "))
        library.borrow_book(book_id, member_id)

    elif choice == "6":
        book_id = int(input("Enter Book ID: "))
        member_id = int(input("Enter Member ID: "))
        library.return_book(book_id, member_id)

    elif choice == "7":
        print("Thank you for using Library Management System!")
        break

    else:
        print("Invalid choice! Please try again.")