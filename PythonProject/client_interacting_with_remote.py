import Pyro4


def main():
    ns = Pyro4.locateNS()

    book_catalog = Pyro4.Proxy(ns.lookup("library.book_catalog"))
    member_manager = Pyro4.Proxy(ns.lookup("library.member_manager"))
    issue_service = Pyro4.Proxy(ns.lookup("library.issue_service"))

    # Asynchronous member registration
    with Pyro4.Proxy(ns.lookup("library.member_manager")) as async_member_manager:
        async_member_manager._pyroAsync()
        future = async_member_manager.register_member("M001", "Alice")
        print("Registering member asynchronously...")

    # Book operations
    print("Books Available:", book_catalog.list_books())
    print("Searching for book ID 002:", book_catalog.search_book("002"))

    # Issue and return books
    print(issue_service.issue_book("002", "M001"))
    print(issue_service.issue_book("002", "M002"))  # Error: Already issued
    print(issue_service.return_book("002"))
    print(issue_service.return_book("002"))  # Error: Already returned


if __name__ == "__main__":
    main()
