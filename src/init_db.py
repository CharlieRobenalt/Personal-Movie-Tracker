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
    watch_date TEXT NOT NULL,
    rating INTEGER NOT NULL check (rating BETWEEN 1 AND 5)
    );
    ''')

# Save changes and close the connection
conn.commit()
conn.close()
print("Database and table created successfully.")