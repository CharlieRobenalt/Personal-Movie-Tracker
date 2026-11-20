### 
# Begin by setting up via terminal input.
###
from src.logger import save_movie
from src.queries import get_watchlist, get_watched_movies, get_favorite_genres, get_favorite_directors, get_favorite_actors
from src.update_delete import watchList_watched, update_movie_info, update_movie_director, add_movie_actor, delete_movie_actor, add_movie_genre, delete_movie_genre, delete_movie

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
    print("Welcome: What Would you like to do?")
    user_choice = None
    while user_choice not in ['1', '2', '3', '4', '5', '6', '7', '8']:
        print("1. Add a movie")
        print("2. View watchlist")
        print("3. View watched movies")
        print("4. View favorite genres")
        print("5. View favorite directors")
        print("6. View favorite actors")
        print("7. View Update/Delete Options")
        print("8. Exit")
        user_choice = input().strip()
    return user_choice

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

def select_movie_id(watchlist_only=False):
    if watchlist_only:
        movies = get_watchlist()
    else:
        movies = get_watchlist() + get_watched_movies()

    if not movies:
        print("No movies Available")
        return None
    
    while True:
        print("Select A Movie: ")
        for idx, movie in enumerate(movies, start=1):
            print(f"{idx}. {movie[1]} ({movie[2]})")

        selection = input("Enter the number of the movie: ").strip()
        if selection.isdigit() and 1 <= int(selection) <= len(movies):
            return movies[int(selection) - 1][0]  # Return the movie_id
        else:
            print("Invalid selection. Please try again.")

def handle_update_delete():
    while True:
        print("Update/Delete Options:")
        print("1. Move a movie from the watchlist to watched movies")
        print("2. Update Movie Information")
        print("3. Update Movie Director")
        print("4. Add Movie Actor")
        print("5. Remove Movie Actor")
        print("6. Add Movie Genre")
        print("7. Remove Movie Genre")
        print("8. Delete Movie")
        print("9. Return to main menu")

        user_input = input("Enter your choice: ").strip()

        match user_input:
            case '1':
                movie_id = select_movie_id(watchlist_only=True)
                if movie_id is not None:
                    watch_year, watch_month = takeWatchDateInput()
                    watch_rating = takeRatingInput()
                    watchList_watched(movie_id, f"{watch_year}-{watch_month:02d}", watch_rating)
                    print("Movie moved from watchlist to watched movies.")
            case '2':
                movie_id = select_movie_id()
                if movie_id is not None:
                    print("Would you like to update the title? (Y/N)")
                    change_title = takeYNinput()
                    new_title = None
                    if change_title == 'Y':
                        new_title = takeMovieTitleInput()

                    print("Would you like to update the release year? (Y/N)")
                    change_release_year = takeYNinput()
                    new_release_year = None
                    if change_release_year == 'Y':
                        new_release_year = takeReleaseYearInput()
                    update_movie_info(movie_id, title=new_title, release_year=new_release_year)
                    print("Movie information updated successfully.")
            case '3':
                movie_id = select_movie_id()
                if movie_id is not None:
                    new_director = input("Enter the name of the new director: ").strip().title()
                    if new_director:
                        update_movie_director(movie_id, new_director)
                        print("Director changed successfully.")
                    else:
                        print("Please try again")
            case '4':
                movie_id = select_movie_id()
                if movie_id is not None:
                    new_actor = input("Enter the name of the actor to add: ").strip().title()
                    if new_actor:
                        add_movie_actor(movie_id, new_actor)
                        print("Actor added successfully.")
                    else: 
                        print("Please try again")
            case '5':
                movie_id = select_movie_id()
                if movie_id is not None:
                    delete_actor = input("Enter Actor name: ").strip().title()
                    if delete_actor:
                        delete_movie_actor(movie_id, delete_actor)
                        print("Actor deleted successfully")
                    else:
                        print("Please try again")
            case '6':
                movie_id = select_movie_id()
                if movie_id is not None:
                    new_genre = input("Enter the name of the genre to add: ").strip().title()
                    if new_genre:
                        add_movie_genre(movie_id, new_genre)
                        print("Genre added successfully.")
                    else:
                        print("Please try again")
            case '7':
                movie_id = select_movie_id()
                if movie_id is not None:
                    delete_genre = input("Enter Genre name: ").strip().title()
                    if delete_genre:
                        delete_movie_genre(movie_id, delete_genre)
                        print("Genre deleted Successfully")
                    else:
                        print("Please try again")
            case '8':
                movie_id = select_movie_id()
                if movie_id is not None:
                    print("Confirm the deletion")
                    y_n = takeYNinput()
                    if y_n == 'Y':
                        delete_movie(movie_id)
                        print("Movie Deleted")
            case '9':
                print("Returning to main menu")
                return
            case _:
                print("Invalid choice. Please try again.")


user_input = Begin_Promt()
while user_input != '8':
    match user_input:
        case '1':
            add_movie()
        case '2':
            print("Watchlist:")
            for movie in get_watchlist():
                print(f" {movie[0]} - {movie[1]} ({movie[2]})")
        case '3':
            print("Watched Movies:")
            for movie in get_watched_movies():
                print(f" {movie[0]} - {movie[1]} ({movie[2]}) - Rating: {movie[4]}")
        case '4':
            print("Favorite Genres:")
            for genre in get_favorite_genres():
                print(f" - {genre[0]}: {genre[1]} movies, Average Rating: {genre[2]}")
        case '5':
            print("Favorite Directors:")
            for director in get_favorite_directors():
                print(f" - {director[0]}: {director[1]} movies, Average Rating: {director[2]}")
        case '6':
            print("Favorite Actors:")
            for actor in get_favorite_actors():
                print(f" - {actor[0]}: {actor[1]} movies, Average Rating: {actor[2]}")
        case '7':
            handle_update_delete()
        case _:
            print("Invalid choice. Please try again.")
    user_input = Begin_Promt()


