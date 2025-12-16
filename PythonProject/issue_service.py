import Pyro4

@Pyro4.expose
class IssueService:
    def __init__(self):
        self.issued_books = {}

    def issue_book(self, book_id, member_id):
        if book_id in self.issued_books:
            return f"Error: Book {book_id} is already issued."
        self.issued_books[book_id] = member_id
        return f"Book {book_id} issued to Member {member_id}."

    def return_book(self, book_id):
        if book_id not in self.issued_books:
            return f"Error: Book {book_id} was not issued."
        del self.issued_books[book_id]
        return f"Book {book_id} returned successfully."

def main():
    daemon = Pyro4.Daemon()
    ns = Pyro4.locateNS()
    uri = daemon.register(IssueService)
    ns.register("library.issue_service", uri)
    print("IssueService ready.")
    daemon.requestLoop()

if __name__ == "__main__":
    main()
