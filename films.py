class Films:
    all_films = []

    def __init__(self, title, year, genre, director):
        self.title = title
        self.year = year
        self.genre = genre
        self.director = director
        Films.all_films.append(self)

    def __str__(self):
        return f'{self.title} ({self.year}) - {self.genre}, режисёр {self.director}'