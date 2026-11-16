### 
# Begin by setting up via terminal input.
###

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
        watch_year = input("Enter the release year (YYYY): ").strip()
        if watch_year.isdigit() and len(watch_year) == 4:
            invalidYear = False
            return watch_year
        else:
            print("Invalid input. Please enter a valid year in YYYY format.")

    invalidMonth = True
    while invalidMonth:
            watch_month = input("Enter the release month (MM): ").strip()
            if watch_month.isdigit() and 1 <= int(watch_month) <= 12:
                invalidMonth = False
                return watch_month
            else:
                print("Invalid input. Please enter a valid month in MM format.")

    return watch_year, watch_month

def takeRatingInput():
    while True:
        rating = input("Enter your rating for the movie (1-5): ").strip()
        if rating.isdigit() and 1 <= int(rating) <= 5:
            return int(rating)
        else:
            print("Invalid input. Please enter a number between 1 and 5.")

def Begin_Promt():
    print("Welcome: Would you like to add a movie? (Y/N)")
    return takeYNinput()

def add_movie():
    movie_title = takeMovieTitleInput()
    watch_status = takeYNinput()
    if watch_status == 'Y':
        watch_year, watch_month = takeWatchDateInput()
        watch_rating = takeRatingInput()
    # Here you can add code to save the movie details to a database or a file
    print(f"Movie '{movie_title}' ({watch_year}-{watch_month}) added successfully!")


add = Begin_Promt()
if add == 'Y':
    add_movie()
else:
    print("No movie added. Exiting the program.")