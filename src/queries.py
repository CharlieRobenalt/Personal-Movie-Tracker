import sqlite3

def get_watchlist():
    conn = sqlite3.connect('data/movies.db')
    cursor = conn.cursor()
    cursor.execute("""
        SELECT movie_id, title, release_date 
        FROM movies WHERE rating IS NULL
        ORDER BY title ASC
    """)
    watchlist = cursor.fetchall()
    conn.close()
    return watchlist

def get_watched_movies():
    conn = sqlite3.connect('data/movies.db')
    cursor = conn.cursor()
    cursor.execute("""
        SELECT movie_id, title, release_date, watch_date, rating 
        FROM movies WHERE rating IS NOT NULL
        ORDER BY rating DESC, title ASC
    """)
    watched_movies = cursor.fetchall()
    conn.close()
    return watched_movies

def get_favorite_genres():
    conn = sqlite3.connect('data/movies.db')
    cursor = conn.cursor()
    cursor.execute('''
        SELECT g.name, COUNT(m.movie_id), ROUND(AVG(m.rating), 2)
        FROM genres g
        JOIN movie_genres mg ON g.genre_id = mg.genre_id
        JOIN movies m ON mg.movie_id = m.movie_id
        WHERE m.rating IS NOT NULL
        GROUP BY g.genre_id, g.name
        ORDER BY AVG(m.rating) DESC, COUNT(m.movie_id) DESC
    ''')
    favorite_genres = cursor.fetchall()
    conn.close()
    return favorite_genres

def get_favorite_directors():
    conn = sqlite3.connect('data/movies.db')
    cursor = conn.cursor()
    cursor.execute('''
        SELECT d.name, COUNT(m.movie_id), ROUND(AVG(m.rating), 2)
        FROM people d
        JOIN movie_credits mc ON d.person_id = mc.person_id and mc.role = 'director'
        Join movies m ON mc.movie_id = m.movie_id
        WHERE m.rating IS NOT NULL
        GROUP BY d.person_id, d.name
        ORDER BY AVG(m.rating) DESC, COUNT(m.movie_id) DESC
    ''')
    favorite_directors = cursor.fetchall()
    conn.close()
    return favorite_directors

def get_favorite_actors():
    conn = sqlite3.connect('data/movies.db')
    cursor = conn.cursor()
    cursor.execute('''
        SELECT a.name, COUNT(m.movie_id), ROUND(AVG(m.rating), 2)
        FROM people a
        JOIN movie_credits mc ON a.person_id = mc.person_id and mc.role = 'actor'
        Join movies m ON mc.movie_id = m.movie_id
        WHERE m.rating IS NOT NULL
        GROUP BY a.person_id, a.name
        ORDER BY AVG(m.rating) DESC, COUNT(m.movie_id) DESC
    ''')
    favorite_actors = cursor.fetchall()
    conn.close()
    return favorite_actors