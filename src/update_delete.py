# Contains functions for updating and deleting movies from the watchlist and watched movies list.
# watchList_watched can move movies from the watchlist to the watched movies list
# update_movie can update any details of a movie in the database
# update_movie_credits can update the credits of a movie in the database
# delete_movie can remove a movie from the database

import sqlite3

# Because the Watchlist and Watched Movies are stored in the same table,
# this function updates the watch_date and rating of a movie to move it
# from the watchlist to the watched movies list.
def watchList_watched(movie_id, watch_date, rating):
    conn = sqlite3.connect('data/movies.db')
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE movies
        SET watch_date = ?, rating = ?
        WHERE movie_id = ?
    """, (watch_date, rating, movie_id))
    conn.commit()
    conn.close()

# Update the details of a movie in the database. 
# This function can update the title, release year, and genres of a movie.
def update_movie(movie_id, title=None, release_year=None, genre=None):
    conn = sqlite3.connect('data/movies.db')
    cursor = conn.cursor()
    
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
    
    if genre is not None:
        # First, delete existing genres for the movie
        cursor.execute("""
            DELETE FROM movie_genres
            WHERE movie_id = ?
        """, (movie_id,))
        
        # Then, insert new genres
        for g in genre:
            cursor.execute("""
                INSERT OR IGNORE INTO genres (name) VALUES (?)
            """, (g,))
            cursor.execute("""
                INSERT INTO movie_genres (movie_id, genre_id)
                SELECT ?, genre_id FROM genres WHERE name = ?
            """, (movie_id, g))
    
    conn.commit()
    conn.close()

# Can update the credits of a movie in the database.
def update_movie_credits(movie_id, director=None, actors=None):
    conn = sqlite3.connect('data/movies.db')
    cursor = conn.cursor()
    
    if director is not None:
        cursor.execute("""
            UPDATE movies
            SET director = ?
            WHERE movie_id = ?
        """, (director, movie_id))
    
    if actors is not None:
        cursor.execute("""
            DELETE FROM movie_credits
            WHERE movie_id = ? AND role = 'actor'
        """, (movie_id,))

        for actor in actors:
            cursor.execute("""
                INSERT OR IGNORE INTO people (name) VALUES (?)
            """, (actor,))
            cursor.execute("""
                INSERT INTO movie_credits (movie_id, person_id, role)
                SELECT ?, person_id, 'actor' FROM people WHERE name = ?
            """, (movie_id, actor))
    
    conn.commit()
    conn.close()

# Delete Cascade is enabled, so deleting a movie will also delete its associated credits and genres.
def delete_movie(movie_id):
    conn = sqlite3.connect('data/movies.db')
    cursor = conn.cursor()
    cursor.execute("""
        DELETE FROM movies
        WHERE movie_id = ?
    """, (movie_id,))
    conn.commit()
    conn.close()