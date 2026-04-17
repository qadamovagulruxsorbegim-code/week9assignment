from dataclasses import dataclass, field

@dataclass
class Book:
    title: str
    price: float
    copies: int

    def value(self) -> float:
        return round(self.price * self.copies, 2)


@dataclass
class Bookstore:
    name: str
    books: list[Book] = field(default_factory=list)
    total_stock_value: float = field(init=False)

    def __post_init__(self):
        self._refresh()

    def _refresh(self):
        self.total_stock_value = round(sum(book.value() for book in self.books), 2)

    def add_book(self, book: Book):
        self.books.append(book)
        self._refresh()

    def sell(self, title: str, qty: int) -> bool:
        for book in self.books:
            if book.title == title:
                if book.copies >= qty:
                    book.copies -= qty
                    self._refresh()
                    return True
                return False
        return False

    def restock(self, title: str, qty: int):
        for book in self.books:
            if book.title == title:
                book.copies += qty
                self._refresh()
                return

    def report(self) -> str:
        lines = [f"{self.name} Catalog:"]
        for book in self.books:
            price_str = f"{book.price}".rstrip('0').rstrip('.') if isinstance(book.price, float) else str(book.price)
            lines.append(f"  {book.title}: {book.copies} copies @ ${price_str} each")
        lines.append(f"Total stock value: ${self.total_stock_value}")
        return "\n".join(lines)