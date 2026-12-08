from book_backward_iterator import BookBackwardIterator
from book_forward_iterator import BookForwardIterator

class BookCollection:
    def __init__(self):
        self.books =[]

    def __get_book__(self, idx):
            return self.books[idx]

    def add_book(self, book):
        self.books.append(book)
        print(book.name, "added to the collection.")

    def display(self):
        for i in range(len(self.books)):
            print("Book:", i+1," ", self.__get_book__(i).name)

    def get_book_by_name(self, name):
        for book in self.books:
            if book.name == name:
                return book

    def remove_book(self, name):
        for book in self.books:
            if book.name == name:
                self.books.remove(book)
                print(book.name, "removed from collection.")
                return True
        print(name, "not found in collection.")
        return False

    def create_forward_iterator(self):
        return BookForwardIterator(self)

    def create_backward_iterator(self):
        return BookBackwardIterator(self)
                
             