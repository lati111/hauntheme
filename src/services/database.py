import sqlite3
from models import playlist

class DB:
    database = sqlite3.connect("data/hauntheme.db")
    playlist_table = "PLAYLIST"
    song_table = "SONG"
    playlist_item_table = "PLAYLIST_ITEM"

    def __init__(self):
        super().__init__()
        self.validateDatabaseSchema()

    def validateDatabaseSchema(self):
        db = self.database.cursor()

        if (not self.tableExists(db, self.playlist_table)):
            print("playlist table missing, creating")
            self.createTable(db, self.playlist_table, [
                "id INTEGER PRIMARY KEY AUTOINCREMENT", 
                "name varchar(64) NOT NULL", 
                "description TEXT NOT NULL", 
                "tags TEXT", 
                "created_at TEXT NOT NULL", 
                "updated_at TEXT NOT NULL"               
            ])
            
            db.executemany(f"INSERT INTO {self.playlist_table} VALUES(NULL, :name, :description, :tags, :created_at, :updated_at)", ([{
                "name": "test playlist", 
                "description": "a test only playlist", 
                "tags": "debug,test", 
                "created_at": "23-07-2026 11:12", 
                "updated_at": "23-07-2026 11:12"
            }]))

            self.database.commit()

        if (not self.tableExists(db, self.song_table)):
            print("song table missing, creating")
            self.createTable(db, self.song_table, [
                "id INTEGER PRIMARY KEY AUTOINCREMENT", 
                "file TEXT NOT NULL", 
                "title varchar(64) NOT NULL", 
                "artist TEXT", 
                "album TEXT", 
                "duration INTEGER", 
                "source TEXT NOT NULL", 
                "created_at TEXT NOT NULL", 
                "updated_at TEXT NOT NULL"               
            ])

            db.executemany(f"INSERT INTO {self.song_table} VALUES(NULL, :file, :title, :artist, :album, :duration, :source, :created_at, :updated_at)", ([{
                "file": "Persona 5 OST - Beneath the Mask.mp3",
                "title": "Persona 5 OST - Beneath the Mask",
                "artist": "Persona",
                "album": "Persona 5",
                "duration": 283, 
                "source": "https://www.youtube.com/watch?v=gFFOXwniVKw&pp=ygUacGVyc29uYSA1IGJlbmVhdGggdGhlIG1hc2s%3D", 
                "created_at": "23-07-2026 11:12", 
                "updated_at": "23-07-2026 11:12"
            }]))

            self.database.commit()

        if (not self.tableExists(db, self.playlist_item_table)):
            print("playlist items table missing, creating")
            self.createTable(db, self.playlist_item_table, [
                "playlist_id INTEGER", 
                "song_id INTEGER", 
                "title varchar(64) NOT NULL", 
                "artist TEXT", 
                "album TEXT", 
                "created_at TEXT NOT NULL", 
                "updated_at TEXT NOT NULL",
                f"FOREIGN KEY(playlist_id) REFERENCES {self.playlist_table}(id)",
                f"FOREIGN KEY(song_id) REFERENCES {self.song_table}(id)"        
            ])

            db.executemany(f"INSERT INTO {self.playlist_item_table} VALUES(:playlist_id, :song_id, :title, :artist, :album, :created_at, :updated_at)", ([{
                "playlist_id": 1,
                "song_id": 1,
                "title": "Beneath the Mask",
                "artist": "Persona",
                "album": "Persona 5",
                "created_at": "23-07-2026 11:12", 
                "updated_at": "23-07-2026 11:12"
            }]))

            self.database.commit()
        db.close()

    def tableExists(self, db, table):
        return db.execute(f"SELECT name FROM sqlite_master WHERE type='table' AND name='{table}';").fetchone() is not None

    def getPlaylists(self):
        db = self.database.cursor()
        data = db.execute(f"SELECT * FROM {self.playlist_table}").fetchall()

        playlists = []
        for playlist_data in data:
            playlists.append(playlist.playlist(playlist_data[0], playlist_data[1], playlist_data[2], playlist_data[3], playlist_data[4], playlist_data[5]))

        return playlists

    def createTable(self, db, table, fields):
        sql = f"CREATE TABLE {table} ("
        first = True
        for field in fields:
            sql = sql + (" " if first else ", ") + field
            first = False
        sql = sql + ")"

        db.execute(sql)



