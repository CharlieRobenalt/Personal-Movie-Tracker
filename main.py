### 
# Begin by setting up via terminal input.
###
from src.logger import save_movie

def takeYNinput():
    while True:
        user_input = input("Please enter Y or N: ").strip().upper()
        if user_input in ['Y', 'N']:
            return user_input
        else:
            print("Invalid input. Please enter Y or N.")

def takeMovieTitleInput():
    while True:
        movie_title = input("Enter the movie title: ").strip()
        if movie_title:
            return movie_title
        else:
            print("Invalid input. Please enter a non-empty movie title.")

def takeReleaseYearInput():
    while True:
        release_year = input("Enter the movie release year (YYYY): ").strip()
        if release_year.isdigit() and len(release_year) == 4:
            return int(release_year)
        else:
            print("Invalid input. Please enter a valid year in YYYY format.")

def takeWatchStatusInput():
    while True:
        watch_status = input("Have you watched the movie? (Y/N): ").strip().upper()
        if watch_status in ['Y', 'N']:
            return watch_status
        else:
            print("Invalid input. Please enter Y or N.")

def takeWatchDateInput():
    invalidYear = True
    while invalidYear:
        watch_year = input("Enter the watch year (YYYY): ").strip()
        if watch_year.isdigit() and len(watch_year) == 4:
            invalidYear = False
            break
        else:
            print("Invalid input. Please enter a valid year in YYYY format.")

    invalidMonth = True
    while invalidMonth:
            watch_month = input("Enter the watch month (MM): ").strip()
            if watch_month.isdigit() and 1 <= int(watch_month) <= 12:
                invalidMonth = False
                break
            else:
                print("Invalid input. Please enter a valid month in MM format.")

    return int(watch_year), int(watch_month)

def takeRatingInput():
    while True:
        rating = input("Enter your rating for the movie (1-5): ").strip()
        if rating.isdigit() and 1 <= int(rating) <= 5:
            return int(rating)
        else:
            print("Invalid input. Please enter a number between 1 and 5.")

def takeMovieDirectorInput():
    addDirector = input("Would you like to add a director? (Y/N): ").strip().upper()
    if addDirector == 'Y':
        while True:
            director = input("Enter the movie director's name: ").strip()
            if director:
                return director
            else:
                print("Invalid input. Please enter a non-empty director name.")
    return None  # Return None if the user chooses not to add a director

def takeMovieActorsInput():
    addActors = input("Would you like to add actors? (Y/N): ").strip().upper()
    actors = []
    if addActors == 'Y':
        while True:
            actor = input("Enter an actor's name (or type 'done' to finish): ").strip()
            if actor.lower() == 'done':
                break
            elif actor:
                actors.append(actor)
            else:
                print("Invalid input. Please enter a non-empty actor name.")
    return actors

def takeMovieGenreInput():
    addGenre = input("Would you like to add a genre? (Y/N): ").strip().upper()
    genres = []
    if addGenre == 'Y':
        while True:
            genre = input("Enter the movie genre( or type 'done' to finish): ").strip()
            if genre.lower() == 'done':
                break
            elif genre:
                genres.append(genre)
            else:
                print("Invalid input. Please enter a non-empty genre.")
    return genres

def Begin_Promt():
    print("Welcome: Would you like to add a movie? (Y/N)")
    return takeYNinput()

def add_movie():
    movie_title = takeMovieTitleInput()
    movie_release_year = takeReleaseYearInput()
    watch_status = takeWatchStatusInput()
    if watch_status == 'Y':
        watch_year, watch_month = takeWatchDateInput()
        watch_rating = takeRatingInput()
        watch_date = f"{watch_year}-{watch_month:02d}"
    else:
        watch_year, watch_month = None, None
        watch_rating = None
        watch_date = None
    movie_director = takeMovieDirectorInput()
    movie_actors = takeMovieActorsInput()
    movie_genres = takeMovieGenreInput()

    print(f"Movie '{movie_title}' watched on ({watch_month}-{watch_year}) added successfully!")
    print(f"Director: {movie_director}")
    print(f"Actors: {', '.join(movie_actors) if movie_actors else 'None'}")
    print(f"Genres: {', '.join(movie_genres) if movie_genres else 'None'}")

    save_movie(movie_title, watch_date, watch_rating, movie_director, movie_actors, movie_genres, movie_release_year)


add = Begin_Promt()
if add == 'Y':
    add_movie()

else:
    print("No movie added. Exiting the program.")