from iterator import Iterator

class BookBackwardIterator(Iterator):
    def __init__(self, book_collection):
        self._book_collection = book_collection
        self._index = len(book_collection.books) - 1

    def has_next(self):
        return self.index >= 0

    def next(self):
        if self.has_next():
            book = self._book_collection.books[self.index]
            self.index -= 1
            return book
        else:
            raise StopIteration