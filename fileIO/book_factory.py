from book import Book


class Book_Factory:
    @staticmethod
    def get_book_from_csv(line):
        tokens = line.split(",")
        book = Book(
            tokens[0],
            tokens[1],
            tokens[2],
            tokens[3],
            tokens[4],
            tokens[5],
            tokens[6],
            tokens[7],
            tokens[8],
            tokens[9],
            tokens[10],
            tokens[11],
            tokens[12],
        )
        return book
