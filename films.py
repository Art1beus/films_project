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



lib = MovieLibrary()

while True:
    print("Выберете команду взаимодействия: Показать/Добавить/Удалить/Выйти.")
    hud = input("Ваша команда: ")
    if hud == "Показать":
        lib.show_films()
    elif hud == "Добавить":
        title = input("Название: ")
        year = input("Год: ")
        genre = input("Жанр: ")
        director = input("Режиссёр: ")
        lib.add_film(title, year, genre, director)
    elif hud == "Удалить":
        title = input("Название для удаления: ")
        lib.del_film(title)
    elif hud == "Выйти":
        print("Производится выход...")
        break
    else:
        print("Неизвестная команда!")