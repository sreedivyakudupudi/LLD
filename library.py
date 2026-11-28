from datetime import datetime, timedelta
from typing import List, Dict, Optional
import uuid


# Book Class
class Book:
    def __init__(self, title: str, author: str):
        self.id = str(uuid.uuid4())
        self.title = title
        self.author = author
        self.available = True

    def mark_issued(self):
        self.available = False

    def mark_returned(self):
        self.available = True

    def __str__(self):
        return f"Book: {self.title} by {self.author} | Available: {self.available}"


# Student Class
class Student:
    def __init__(self, name: str):
        self.id = str(uuid.uuid4())
        self.name = name

    def __str__(self):
        return f"Student: {self.name}"


# Book Issue Record
class BookIssue:
    def __init__(self, book: Book, student: Student, issue_date: datetime, return_date: Optional[datetime] = None):
        self.id = str(uuid.uuid4())
        self.book = book
        self.student = student
        self.issue_date = issue_date
        self.return_date = return_date

    def is_overdue(self) -> bool:
        if self.return_date is None:
            due_date = self.issue_date + timedelta(days=14)  # 2 weeks loan period
            return datetime.now() > due_date
        return False

    def __str__(self):
        return f"{self.book.title} issued to {self.student.name} on {self.issue_date.strftime('%Y-%m-%d')} | Returned: {self.return_date is not None}"


# Repository: Book
class BookRepository:
    def __init__(self):
        self.books: Dict[str, Book] = {}

    def add_book(self, book: Book):
        self.books[book.id] = book

    def get_all_books(self) -> List[Book]:
        return list(self.books.values())

    def get_available_books(self) -> List[Book]:
        return [b for b in self.books.values() if b.available]

    def get_book_by_id(self, book_id: str) -> Optional[Book]:
        return self.books.get(book_id)


# Repository: Student
class StudentRepository:
    def __init__(self):
        self.students: Dict[str, Student] = {}

    def add_student(self, student: Student):
        self.students[student.id] = student

    def get_student_by_id(self, student_id: str) -> Optional[Student]:
        return self.students.get(student_id)


# Book Issue Service
class BookService:
    def __init__(self):
        self.issues: List[BookIssue] = []

    def issue_book(self, book: Book, student: Student) -> Optional[BookIssue]:
        if not book.available:
            print(f"Book '{book.title}' is not available.")
            return None
        book.mark_issued()
        issue = BookIssue(book, student, datetime.now())
        self.issues.append(issue)
        return issue

    def return_book(self, book_id: str, student_id: str) -> bool:
        for issue in self.issues:
            if issue.book.id == book_id and issue.student.id == student_id and issue.return_date is None:
                issue.return_date = datetime.now()
                issue.book.mark_returned()
                return True
        return False

    def get_books_issued_to_student(self, student: Student) -> List[BookIssue]:
        return [issue for issue in self.issues if issue.student.id == student.id and issue.return_date is None]

    def get_overdue_books(self) -> List[BookIssue]:
        return [issue for issue in self.issues if issue.is_overdue()]

def main():
    book_repo = BookRepository()
    student_repo = StudentRepository()
    book_service = BookService()

    print("📚 Welcome to Library Management System 📚")

    while True:
        print("\nSelect an option:")
        print("1. Add Book")
        print("2. Register Student")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Show Issued Books for Student")
        print("6. Show Available Books")
        print("7. Show Overdue Books")
        print("0. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            title = input("Enter book title: ")
            author = input("Enter author name: ")
            book = Book(title, author)
            book_repo.add_book(book)
            print(f"✅ Book '{title}' added.")

        elif choice == "2":
            name = input("Enter student name: ")
            student = Student(name)
            student_repo.add_student(student)
            print(f"✅ Student '{name}' registered and id is {student.id1}.")

        elif choice == "3":
            student_id = input("Enter student ID: ")
            student = student_repo.get_student_by_id(student_id)
            if not student:
                print("❌ Student not found.")
                continue

            books = book_repo.get_available_books()
            if not books:
                print("❌ No available books.")
                continue

            print("Available books:")
            for i, book in enumerate(books):
                print(f"{i + 1}. {book.title} by {book.author} (ID: {book.id})")

            book_choice = int(input("Select book number to issue: ")) - 1
            if 0 <= book_choice < len(books):
                issue = book_service.issue_book(books[book_choice], student)
                if issue:
                    print(f"✅ Book '{books[book_choice].title}' issued to {student.name}.")
                else:
                    print("❌ Failed to issue book.")
            else:
                print("❌ Invalid book choice.")

        elif choice == "4":
            student_id = input("Enter student ID: ")
            student = student_repo.get_student_by_id(student_id)
            if not student:
                print("❌ Student not found.")
                continue

            issued = book_service.get_books_issued_to_student(student)
            if not issued:
                print("ℹ️ No books issued.")
                continue

            print("Issued books:")
            for i, record in enumerate(issued):
                print(f"{i + 1}. {record.book.title} (ID: {record.book.id})")

            book_choice = int(input("Select book number to return: ")) - 1
            if 0 <= book_choice < len(issued):
                success = book_service.return_book(issued[book_choice].book.id, student.id)
                if success:
                    print("✅ Book returned.")
                else:
                    print("❌ Failed to return book.")
            else:
                print("❌ Invalid choice.")

        elif choice == "5":
            student_id = input("Enter student ID: ")
            student = student_repo.get_student_by_id(student_id)
            if not student:
                print("❌ Student not found.")
                continue

            print(f"📘 Books issued to {student.name}:")
            records = book_service.get_books_issued_to_student(student)
            for record in records:
                print(f"- {record.book.title} | Issued on: {record.issue_date.date()}")

        elif choice == "6":
            print("📗 Available books:")
            for book in book_repo.get_available_books():
                print(f"- {book.title} by {book.author} (ID: {book.id})")

        elif choice == "7":
            print("📕 Overdue books:")
            overdue = book_service.get_overdue_books()
            for record in overdue:
                print(f"- {record.book.title} issued to {record.student.name} on {record.issue_date.date()}")

        elif choice == "0":
            print("👋 Exiting... Goodbye!")
            break

        else:
            print("❌ Invalid choice. Try again.")

if __name__ == "__main__":
    main()

    # Check Available Books
    print("\nAvailable books in library:")
    for book in book_repo.get_available_books():
        print(book)

    # (Optional) Show Overdue Books
    print("\nOverdue Books:")
    for record in book_service.get_overdue_books():
        print(record)


# def run_from_driver_file(file_path):
#     book_repo = BookRepository()
#     student_repo = StudentRepository()
#     book_service = BookService()

#     student_map = {}  # name -> student_id
#     book_map = {}     # title -> book_id

#     with open(file_path, "r") as file:
#         for line in file:
#             parts = line.strip().split()
#             if not parts:
#                 continue

#             command = parts[0]

#             if command == "ADD_BOOK":
#                 title = parts[1].replace("_", " ")
#                 author = parts[2].replace("_", " ")
#                 book = Book(title, author)
#                 book_repo.add_book(book)
#                 book_map[title] = book.id
#                 print(f"✅ Book '{title}' added with ID {book.id}.")

#             elif command == "REGISTER_STUDENT":
#                 name = parts[1].replace("_", " ")
#                 student = Student(name)
#                 student_repo.add_student(student)
#                 student_map[name] = student.id
#                 print(f"✅ Student '{name}' registered with ID {student.id}.")

#             elif command == "ISSUE_BOOK":
#                 student_id = parts[1]
#                 book_id = parts[2]
#                 student = student_repo.get_student_by_id(student_id)
#                 book = book_repo.get_book_by_id(book_id)

#                 if student and book:
#                     issue = book_service.issue_book(book, student)
#                     if issue:
#                         print(f"✅ Book '{book.title}' issued to {student.name}.")
#                     else:
#                         print("❌ Issue failed.")
#                 else:
#                     print("❌ Invalid book or student ID.")

#             elif command == "RETURN_BOOK":
#                 student_id = parts[1]
#                 book_id = parts[2]
#                 success = book_service.return_book(book_id, student_id)
#                 print(f"✅ Returned book? {'Yes' if success else 'No'}")

#             elif command == "SHOW_ISSUED":
#                 student_id = parts[1]
#                 student = student_repo.get_student_by_id(student_id)
#                 if not student:
#                     print("❌ Student not found.")
#                     continue
#                 records = book_service.get_books_issued_to_student(student)
#                 print(f"📘 Books issued to {student.name}:")
#                 for record in records:
#                     print(f"- {record.book.title} | Issued on {record.issue_date.date()}")

#             elif command == "SHOW_AVAILABLE_BOOKS":
#                 print("📗 Available books:")
#                 for book in book_repo.get_available_books():
#                     print(f"- {book.title} by {book.author} (ID: {book.id})")

#             elif command == "SHOW_OVERDUE":
#                 print("📕 Overdue books:")
#                 for record in book_service.get_overdue_books():
#                     print(f"- {record.book.title} issued to {record.student.name} on {record.issue_date.date()}")

#             elif command == "GET_STUDENT_ID":
#                 name = parts[1].replace("_", " ")
#                 print(f"ID of student '{name}': {student_map.get(name)}")

#             elif command == "GET_BOOK_ID":
#                 title = parts[1].replace("_", " ")
#                 print(f"ID of book '{title}': {book_map.get(title)}")

#             else:
#                 print(f"❌ Unknown command: {command}")


# if __name__ == "__main__":
#     run_from_driver_file("input.txt")
