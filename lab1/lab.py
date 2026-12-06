class LibraryException(Exception):
    """Собственное исключение для ошибок библиотеки."""
    pass


class Book:
    """Класс для представления книги."""
    def __init__(self, title: str, author: str, year: int) -> None:
        if not isinstance(title, str) or not title.strip():
            raise TypeError("Название книги должно быть непустой строкой")
        if not isinstance(author, str) or not author.strip():
            raise TypeError("Автор должен быть непустой строкой")
        if not isinstance(year, int):
            raise TypeError("Год издания должен быть целым числом")
        self.title: str = title
        self.author: str = author
        self.year: int = year
        self.is_available: bool = True

    def __str__(self) -> str:
        status = "доступна" if self.is_available else "выдана"
        return f"'{self.title}' — {self.author} ({self.year}) [{status}]"


class Reader:
    """Класс для представления читателя."""
    _id_counter: int = 0

    def __init__(self, name: str) -> None:
        if not isinstance(name, str) or not name.strip():
            raise TypeError("Имя читателя должно быть непустой строкой")
        Reader._id_counter += 1
        self.reader_id: int = Reader._id_counter
        self.name: str = name
        self.borrowed_books: list[Book] = []

    def get_id(self) -> int:
        """Возвращает идентификатор читателя."""
        return self.reader_id

    def __str__(self) -> str:
        return f"Читатель #{self.reader_id}: {self.name}"


class LibraryLog:
    """Класс для записи события библиотеки с порядковым номером."""
    _counter: int = 0

    def __init__(self, message: str) -> None:
        if not isinstance(message, str):
            raise TypeError("Сообщение должно быть строкой")
        LibraryLog._counter += 1
        self.order: int = LibraryLog._counter
        self.message: str = message

    def __str__(self) -> str:
        return f"[{self.order}] {self.message}"


class LibraryMonitor:
    """Класс для ведения журнала событий библиотеки."""
    def __init__(self) -> None:
        self.logs: list[LibraryLog] = []

    def add_record(self, log_entry: LibraryLog) -> None:
        """Добавление записи в журнал."""
        if not isinstance(log_entry, LibraryLog):
            raise TypeError("Ожидается объект типа LibraryLog")
        self.logs.append(log_entry)

    def print_logs(self) -> None:
        """Вывод всех записей журнала."""
        print("Журнал событий библиотеки")
        for log in self.logs:
            print(log)
        print()

    def clear(self) -> None:
        """Очистка журнала."""
        self.logs.clear()


class Library:
    """Класс для представления библиотеки."""
    def __init__(self) -> None:
        self.books: list[Book] = []
        self.readers: dict[int, Reader] = {}
        self.monitor = LibraryMonitor()

    def add_book(self, book: Book) -> None:
        """Добавление книги в фонд библиотеки."""
        if not isinstance(book, Book):
            raise TypeError("Ожидается объект типа Book")
        self.books.append(book)
        self.monitor.add_record(LibraryLog(f"Добавлена книга: {book.title}"))

    def register_reader(self, reader: Reader) -> None:
        """Регистрация читателя в библиотеке."""
        if reader.get_id() in self.readers:
            raise LibraryException(f"Читатель с ID {reader.get_id()} уже зарегистрирован")
        self.readers[reader.get_id()] = reader
        self.monitor.add_record(LibraryLog(f"Зарегистрирован читатель: {reader.name}"))

    def lend_book(self, reader_id: int, book: Book) -> None:
        """Выдача книги читателю."""
        if reader_id not in self.readers:
            raise LibraryException(f"Читатель с ID {reader_id} не найден")
        if book not in self.books:
            raise LibraryException(f"Книга '{book.title}' отсутствует в фонде")
        if not book.is_available:
            raise LibraryException(f"Книга '{book.title}' уже выдана")
        book.is_available = False
        self.readers[reader_id].borrowed_books.append(book)
        self.monitor.add_record(
            LibraryLog(f"Книга '{book.title}' выдана читателю {self.readers[reader_id].name}")
        )

    def return_book(self, reader_id: int, book: Book) -> None:
        """Возврат книги читателем."""
        if reader_id not in self.readers:
            raise LibraryException(f"Читатель с ID {reader_id} не найден")
        reader = self.readers[reader_id]
        if book not in reader.borrowed_books:
            raise LibraryException(f"Читатель {reader.name} не брал книгу '{book.title}'")
        reader.borrowed_books.remove(book)
        book.is_available = True
        self.monitor.add_record(
            LibraryLog(f"Книга '{book.title}' возвращена читателем {reader.name}")
        )
