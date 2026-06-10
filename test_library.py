from library import Book, Library


def test_book_initialization():
    book = Book("Clean Code", "Robert C. Martin")
    assert book.title == "Clean Code"
    assert book.author == "Robert C. Martin"
    assert book.available is True


def test_book_borrow_success():
    book = Book("Clean Code", "Robert C. Martin")
    success = book.borrow()
    assert success is True
    assert book.available is False


def test_book_borrow_not_available():
    book = Book("Clean Code", "Robert C. Martin")
    book.borrow()
    success = book.borrow()
    assert success is False
    assert book.available is False


def test_return_book():
    book = Book("Clean Code", "Robert C. Martin")
    book.borrow()
    book.return_book()
    assert book.available is True


# Library Tests
def test_library_initialization():
    lib = Library()
    assert lib.books == []


def test_add_book():
    lib = Library()
    lib.add_book("Dune", "Frank Herbert")
    assert len(lib.books) == 1
    assert lib.books[0].title == "Dune"
    assert lib.books[0].author == "Frank Herbert"
    assert lib.books[0].available is True


def test_is_available_exists():
    lib = Library()
    lib.add_book("Dune", "Frank Herbert")
    assert lib.is_available("Dune") is True


def test_is_available_not_exists():
    lib = Library()
    assert lib.is_available("Unknown") is False


def test_borrow_book_available():
    lib = Library()
    lib.add_book("Dune", "Frank Herbert")
    result = lib.borrow_book("Dune")
    assert result is True
    assert lib.books[0].available is False


def test_borrow_book_already_borrowed():
    lib = Library()
    lib.add_book("Dune", "Frank Herbert")
    lib.borrow_book("Dune")
    result = lib.borrow_book("Dune")
    assert result is False


def test_borrow_book_not_in_library():
    lib = Library()
    result = lib.borrow_book("Unknown")
    assert result is False


def test_return_book_valid():
    lib = Library()
    lib.add_book("Dune", "Frank Herbert")
    lib.borrow_book("Dune")
    result = lib.return_book("Dune")
    assert result is True
    assert lib.books[0].available is True


def test_return_book_not_exists():
    lib = Library()
    result = lib.return_book("Unknown")
    assert result is False


def test_return_book_already_available():
    lib = Library()
    lib.add_book("Dune", "Frank Herbert")
    result = lib.return_book("Dune")
    assert result is True