class Book:
    def __init__(self, id, title, author, price, genres):
        self.id = id
        self.title = title
        self.author = author
        self.price = price
        self.genres = genres #list of genres

    def __repr__(self):
        return f"{self.id}: {self.title} by {self.author} - ${self.price:.2f} ({self.get_genre_str()})"

    def get_genre_str(self):
        return ", ".join(self.genres)
