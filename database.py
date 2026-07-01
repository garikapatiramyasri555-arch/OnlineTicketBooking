import sqlite3

conn = sqlite3.connect('ticket.db')

cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    password TEXT
)
''')
cursor.execute('''
CREATE TABLE IF NOT EXISTS bookings(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    movie_name TEXT,
    seats INTEGER
)
''')

conn.commit()

conn.close()

print("Database Created Successfully")