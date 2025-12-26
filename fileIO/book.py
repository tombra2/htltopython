class Book:

    def __init__(
        self,
        id,
        title,
        author,
        publishday,
        pages,
        read,
        genre,
        isbn,
        price,
        language,
        publisher,
        rating,
        tags,
    ):
        self.id = id
        self.title = title
        self.author = author
        self.publishday = publishday
        self.pages = int(pages)
        self.read = read.lower() == "true"
        self.genre = genre
        self.isbn = isbn
        self.price = float(price)
        self.language = language
        self.publisher = publisher
        self.rating = float(rating)
        self.tags = tags

    def __str__(self) -> str:
        return f"ID: {self.id}| Title: {self.title} Author: {self.author} Price: {self.price}"
