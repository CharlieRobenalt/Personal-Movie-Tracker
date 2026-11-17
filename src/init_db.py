# Import sqlite3 and create a database
import sqlite3
# Connect to movies.db (or create it if it doesn't exist)
conn = sqlite3.connect('data/movies.db')
cursor = conn.cursor()

#Enable foreign key support
cursor.execute("PRAGMA foreign_keys = ON;")

# Create the core movie table
cursor.execute('''
CREATE TABLE IF NOT EXISTS movies (
    movie_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    release_year INTEGER,
    watch_date TEXT,
    rating INTEGER check (rating IS NULL OR rating BETWEEN 1 AND 5)
);
''')

# Create the people table 
cursor.execute('''
CREATE TABLE IF NOT EXISTS people (
    person_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
);
''')

# Create the movie_credits table
cursor.execute('''
CREATE TABLE IF NOT EXISTS movie_credits (
    movie_id INTEGER NOT NULL,
    person_id INTEGER NOT NULL,
    role TEXT NOT NULL CHECK(role IN ('director', 'actor')),
    PRIMARY KEY (movie_id, person_id, role),
    FOREIGN KEY (movie_id) REFERENCES movies(movie_id) ON DELETE CASCADE,
    FOREIGN KEY (person_id) REFERENCES people(person_id) ON DELETE CASCADE
);
''')

# Create genre table
cursor.execute('''
CREATE TABLE IF NOT EXISTS genres (
    genre_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
);
''')

# Create movie_genres table
cursor.execute('''
CREATE TABLE IF NOT EXISTS movie_genres (
    movie_id INTEGER NOT NULL,
    genre_id INTEGER NOT NULL,
    PRIMARY KEY (movie_id, genre_id),
    FOREIGN KEY (movie_id) REFERENCES movies(movie_id) ON DELETE CASCADE,
    FOREIGN KEY (genre_id) REFERENCES genres(genre_id) ON DELETE CASCADE
);
''')

# Save changes and close the connection
conn.commit()
conn.close()
print("Database and table created successfully.")