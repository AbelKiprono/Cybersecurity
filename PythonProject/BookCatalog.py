import Pyro4

@Pyro4.expose
class BookCatalog:
    def __init__(self):
        self.books = {"001": "Python Programming", "002": "Distributed Systems", "003": "Machine Learning"}

    def list_books(self):
        return self.books

    def search_book(self, book_id):
        return self.books.get(book_id, "Book not found")

def main():
    daemon = Pyro4.Daemon()
    ns = Pyro4.locateNS()
    uri = daemon.register(BookCatalog)
    ns.register("library.book_catalog", uri)
    print("BookCatalog service ready.")
    daemon.requestLoop()

if __name__ == "__main__":
    main()
