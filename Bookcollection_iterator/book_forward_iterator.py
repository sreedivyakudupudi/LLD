from iterator import Iterator

class BookForwardIterator(Iterator):
    def __init__(self, book_collection):
        self._book_collection = book_collection
        self._index = 0

    def has_next(self):
        return self._index < len(self._book_collection.books)

    def next(self):
        if self.has_next():
            book = self._book_collection.books[self._index]
            self._index += 1
            return book
        else:
            raise StopIteration