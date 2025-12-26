## Books by David in Python
from book import Book
from book_factory import Book_Factory

file = open("booklist.csv", "r")

list_of_books: list[Book] = []

file.readline()
for line in file:
    line = line.strip()
    book = Book_Factory.get_book_from_csv(line)
    list_of_books.append(book)

teurestes_buch = max(list_of_books, key=lambda book: book.price)
print(teurestes_buch)
