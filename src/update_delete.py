# Contains functions for updating and deleting movies from the watchlist and watched movies list.
# watchList_watched can move movies from the watchlist to the watched movies list
# update_movie_info can update the title or release year of a movie in the database
# update_movie_director can replace the director of a movie in the database
# add_movie_actor and remove_movie_actor can add or remove an individual actor from a movie
# add_movie_genre and remove_movie_genre can add or remove an individual genre from a movie
# delete_movie can remove a movie from the database

import sqlite3
from src.logger import get_or_create_person, get_or_create_genre

# Because the Watchlist and Watched Movies are stored in the same table,
# this function updates the watch_date and rating of a movie to move it
# from the watchlist to the watched movies list.
def watchList_watched(movie_id, watch_date, rating):
    conn = sqlite3.connect('data/movies.db')
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")

    cursor.execute("""
        UPDATE movies
        SET watch_date = ?, rating = ?
        WHERE movie_id = ?
    """, (watch_date, rating, movie_id))
    conn.commit()
    conn.close()

# Update the details of a movie in the database. 
# This function can update the title, and release year
def update_movie_info(movie_id, title=None, release_year=None):
    conn = sqlite3.connect('data/movies.db')
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")
    
    if title is not None:
        cursor.execute("""
            UPDATE movies
            SET title = ?
            WHERE movie_id = ?
        """, (title, movie_id))
    
    if release_year is not None:
        cursor.execute("""
            UPDATE movies
            SET release_year = ?
            WHERE movie_id = ?
        """, (release_year, movie_id))
    
    conn.commit()
    conn.close()

def update_movie_director(movie_id, director_name):
    conn = sqlite3.connect('data/movies.db')
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")

    # Get or create the director
    director_id = get_or_create_person(cursor, name=director_name.strip().title())

    # Remove existing director credits for this movie
    cursor.execute("""
        DELETE FROM movie_credits
        WHERE movie_id = ? AND role = 'director'
    """, (movie_id,))

    # Add the new director credit
    cursor.execute("""
        INSERT OR IGNORE INTO movie_credits
        (movie_id, person_id, role) VALUES (?, ?, 'director')
    """, (movie_id, director_id))

    conn.commit()
    conn.close()

# Can update the credits of a movie in the database.
def add_movie_actor(movie_id, actor_name):
    conn = sqlite3.connect('data/movies.db')
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")

    name = actor_name.strip().title()
    person_id = get_or_create_person(cursor, name=name)

    cursor.execute("""
        INSERT OR IGNORE INTO movie_credits
        (movie_id, person_id, role) VALUES (?, ?, 'actor')
    """, (movie_id, person_id))

    conn.commit()
    conn.close()

def add_movie_genre(movie_id, genre_name):
    conn = sqlite3.connect('data/movies.db')
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")
    
    name = genre_name.strip().title()
    genre_id = get_or_create_genre(cursor, name=name)

    cursor.execute("""
        INSERT OR IGNORE INTO movie_genres
        (movie_id, genre_id) VALUES (?, ?)
    """, (movie_id, genre_id))

    conn.commit()
    conn.close()

def delete_movie_actor(movie_id, actor_name):
    conn = sqlite3.connect('data/movies.db')
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")

    name = actor_name.strip().title()

    cursor.execute("SELECT person_id FROM people WHERE name = ?", (name,))
    result = cursor.fetchone()

    if result:
        person_id = result[0]
    else:
        conn.close()
        return

    cursor.execute("""
        DELETE FROM movie_credits
        WHERE movie_id = ? AND person_id = ? AND role = 'actor'
    """, (movie_id, person_id))

    conn.commit()
    conn.close()


def delete_movie_genre(movie_id, genre_name):
    conn = sqlite3.connect('data/movies.db')
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")

    name = genre_name.strip().title()

    cursor.execute("SELECT genre_id FROM genres WHERE name = ?", (name,))
    result = cursor.fetchone()

    if result:
        genre_id = result[0]
    else:
        conn.close()
        return

    cursor.execute("""
        DELETE FROM movie_genres
        WHERE movie_id = ? AND genre_id = ?
    """, (movie_id, genre_id))

    conn.commit()
    conn.close()


# Delete Cascade is enabled, so deleting a movie will also delete its associated credits and genres.
def delete_movie(movie_id):
    conn = sqlite3.connect('data/movies.db')
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")

    cursor.execute("""
        DELETE FROM movies
        WHERE movie_id = ?
    """, (movie_id,))
    conn.commit()
    conn.close()