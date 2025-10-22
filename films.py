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



class MovieLibrary:
    def show_films(self):
        if not Films.all_films:
            print('Здесь пока нет фильмов')
            return
        for film in Films.all_films:
            print(film)

    def add_film(self, title, year, genre, director):
        Films(title, year, genre, director)
        print(f'{title} был добавлен в библиотеку')

    def del_film(self, title):
        for film in Films.all_films:
            if film.title.lower() == title.lower():
                Films.all_films.remove(film)
                print(f'Фильм {title} был удалён из вашей библиотеки')
                return
        print('Данный фильм не обнаружен')