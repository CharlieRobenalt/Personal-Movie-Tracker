import sqlite3

# Method to save a movie to the database
def save_movie(title, watch_date, rating):
    # Connect to movies.db
    conn = sqlite3.connect('data/movies.db')
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")
    # Add the movie to the database
    cursor.execute(
        "INSERT INTO movies (title, watch_date, rating) VALUES (?, ?, ?);",
        (title, watch_date, rating)
    )
    # Save changes and close the connection
    conn.commit()
    conn.close()




