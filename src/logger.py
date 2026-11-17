import sqlite3

# Method to save a movie to the database
def save_movie(title, watch_date, rating, director_name, cast_names, genre_names, movie_release_year):
    # Connect to movies.db
    conn = sqlite3.connect('data/movies.db')
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")
    # Add the movie to the database
    cursor.execute(
        "INSERT INTO movies (title, release_year, watch_date, rating) VALUES (?, ?, ?, ?);",
        (title, movie_release_year, watch_date, rating)
    )
    movie_id = cursor.lastrowid  # Get the ID of the newly inserted movie

    # Add the director to the database and get their ID
    if director_name:
        director_id = get_or_create_person(cursor, director_name.strip().title())

        # Use director_id and movie_id to insert into movie_credits
        cursor.execute(
            "INSERT OR IGNORE INTO movie_credits (movie_id, person_id, role) VALUES (?, ?, 'director');",
            (movie_id, director_id)
        )

    # Add each actor to the database and get their IDs
    for actor_name in cast_names:
        actor_id = get_or_create_person(cursor, actor_name.strip().title())
        # Use actor_id and movie_id to insert into movie_credits
        cursor.execute(
            "INSERT OR IGNORE INTO movie_credits (movie_id, person_id, role) VALUES (?, ?, 'actor');",
            (movie_id, actor_id)
        )

    # Add each genre to the database and get their IDs
    for genre_name in genre_names:
        genre_id = get_or_create_genre(cursor, genre_name.strip().title())
        # Use genre_id and movie_id to insert into movie_genres
        cursor.execute(
            "INSERT OR IGNORE INTO movie_genres (movie_id, genre_id) VALUES (?, ?);",
            (movie_id, genre_id)
        )

    # Save changes and close the connection
    conn.commit()
    conn.close()


def get_or_create_person(cursor, name):
    # Check if the person already exists in the database
    cursor.execute("SELECT person_id FROM people WHERE name = ?", (name,))
    result = cursor.fetchone()
    if result:
        return result[0]  # Return the existing person_id
    else:
        # Insert the new person into the database
        cursor.execute("INSERT INTO people (name) VALUES (?);", (name,))
        return cursor.lastrowid  # Return the newly created person_id

def get_or_create_genre(cursor, name):
    # Check if the genre already exists in the database
    cursor.execute("SELECT genre_id FROM genres WHERE name = ?", (name,))
    result = cursor.fetchone()
    if result:
        return result[0]  # Return the existing genre_id
    else:
        # Insert the new genre into the database
        cursor.execute("INSERT INTO genres (name) VALUES (?);", (name,))
        return cursor.lastrowid  # Return the newly created genre_id


