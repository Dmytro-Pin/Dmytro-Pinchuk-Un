class Book:
    def __init__(self, title: str, author: str, pages: int) -> None:
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self) -> str:
        return f"«{self.title}» — {self.author} ({self.pages} стор.)"


book = Book("Чистий код", "Роберт Мартін", 464)
print(book)
print("Текстове представлення:", str(book))