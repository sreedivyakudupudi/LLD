from book import Book
from book_collection import BookCollection


def main():
    collection = BookCollection()
    collection.add_book(Book("Rich Dad Poor Dad"))
    collection.add_book(Book("Wings of Fire"))
    collection.add_book(Book("Harry Potter"))

    forward_iterator = collection.create_forward_iterator()
    print("\nForward Iterator: ")
    while forward_iterator.has_next():
        book = forward_iterator.next()
        print(book.name)

    print("\nDisplay collection:")
    collection.display()
    collection.remove_book("Wings of Fire")
    print("\nDisplay collection:")
    collection.display()
    collection.add_book(Book("General Knowledge"))
    print("\nDisplay collection:")
    collection.display()

    backward_iterator = collection.create_backward_iterator()
    print("\nBackward Iterator: ")
    while backward_iterator.has_next():
        book = backward_iterator.next()
        print(book.name)

if __name__=='__main__':
    main()

