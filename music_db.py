import sqlite3

# Connect to the database
conn = sqlite3.connect("music.db")
cursor = conn.cursor()

# Enable foreign key enforcement
cursor.execute("PRAGMA foreign_keys = ON")

# Create artists table
cursor.execute("""
CREATE TABLE IF NOT EXISTS artists (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    genre TEXT
)
""")

# Create albums table
cursor.execute("""
CREATE TABLE IF NOT EXISTS albums (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    year INTEGER,
    artist_id INTEGER,
    FOREIGN KEY (artist_id) REFERENCES artists(id)
)
""")

# Clear existing data (optional for repeatable runs)
cursor.execute("DELETE FROM albums")
cursor.execute("DELETE FROM artists")

# Insert artists
artists = [
    ("Taylor Swift", "Pop"),
    ("The Beatles", "Rock"),
    ("Kendrick Lamar", "Hip-Hop")
]

cursor.executemany(
    "INSERT INTO artists (name, genre) VALUES (?, ?)",
    artists
)

# Insert albums
albums = [
    ("1989", 2014, 1),
    ("Midnights", 2022, 1),
    ("Abbey Road", 1969, 2),
    ("Let It Be", 1970, 2),
    ("DAMN.", 2017, 3)
]

cursor.executemany(
    "INSERT INTO albums (title, year, artist_id) VALUES (?, ?, ?)",
    albums
)

# Save changes
conn.commit()

# Query albums with artist names
cursor.execute("""
SELECT albums.title, albums.year, artists.name
FROM albums
JOIN artists
ON albums.artist_id = artists.id
""")

results = cursor.fetchall()

# Print results
print("Albums in the database:\n")

for title, year, artist in results:
    print(f'"{title}" ({year}) belongs to {artist}')

# Close connection
conn.close()