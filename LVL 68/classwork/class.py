# 1) შექმენით Movie კლასი(movieTitle, director, year).
# გამოიყენეთ @classmethod, რომ f სტრინგით გამოიტანოთ display_info ფუნქციით ფილმის მონაცემები.


# class Movie:
#     def __init__(self, movieTitle, director, year):
#         self.movieTitle = movieTitle
#         self.director = director
#         self.year = year

#     @classmethod
#     def display_info(cls, movie):
#         return f"ფილმი {movie.movieTitle}, რეჟისორი:{movie.director}, წელი:{movie.year}"

# movie1 = Movie("City Of God", "Fernando Meirelles", "2002")
# print(Movie.display_info(movie1))



# 2) შექმენით Profile კლასი (username, creationDate).
# გამოიყენეთ @staticmethod, რომ f სტრინგით გამოიტანოთ get_user_info მეთოდით მომხმარებლის პროფილის მონაცემები.


class Profile:
    def __init__(self, username, creationDate):
        self.username = username
        self.creationDate = creationDate

    @staticmethod
    def get_user_info(cls, profile):
        return f"მომხმარებელი: {profile.username}, შექმნის თარიღი {profile.creationDate}"

user_profile = Profile("Matteo", "10/08/2026")
print(Profile.user_profile(profile))