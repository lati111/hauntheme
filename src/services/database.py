import sqlite3
from models import playlist, song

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

            db.executemany(f"INSERT INTO {self.song_table} VALUES(NULL, :file, :title, :artist, :album, :duration, :source, :created_at, :updated_at)", ([
                {
                "file": "Persona 5 OST - Beneath the Mask.mp3",
                "title": "Persona 5 OST - Beneath the Mask",
                "artist": "Persona",
                "album": "Persona 5",
                "duration": 283, 
                "source": "https://www.youtube.com/watch?v=gFFOXwniVKw&pp=ygUacGVyc29uYSA1IGJlbmVhdGggdGhlIG1hc2s%3D", 
                "created_at": "23-07-2026 11:12", 
                "updated_at": "23-07-2026 11:12"
            }, {
                "file": "Enter Pharloom - Hollow Knight Silksong OST Official Soundtrack Original Score.mp3",
                "title": "Enter Pharloom - Hollow Knight Silksong OST Official Soundtrack Original Score",
                "artist": "Quivox",
                "album": "Silksong OST",
                "duration": 125, 
                "source": "https://www.youtube.com/watch?v=yUfD7w5y3Ug&list=PLbNT78Q7M14yC4iIN4RaQqGa6q6zY6bqc", 
                "created_at": "23-07-2026 11:12", 
                "updated_at": "23-07-2026 11:12"
            }, {
                "file": "Hades II - Coral Crown.mp3",
                "title": "Hades II - Coral Crown",
                "artist": "Supergiant Games",
                "album": None,
                "duration": 246, 
                "source": "https://www.youtube.com/watch?v=N7QSavYWEE0", 
                "created_at": "23-07-2026 11:12", 
                "updated_at": "23-07-2026 11:12"
            }]))

            self.database.commit()

        if (not self.tableExists(db, self.playlist_item_table)):
            print("playlist items table missing, creating")
            self.createTable(db, self.playlist_item_table, [
                "playlist_id INTEGER", 
                "song_id INTEGER", 
                "file TEXT NOT NULL", 
                "title varchar(64)", 
                "artist TEXT", 
                "album TEXT", 
                "created_at TEXT NOT NULL", 
                "updated_at TEXT NOT NULL",
                f"FOREIGN KEY(playlist_id) REFERENCES {self.playlist_table}(id)",
                f"FOREIGN KEY(song_id) REFERENCES {self.song_table}(id)"        
            ])

            db.executemany(f"INSERT INTO {self.playlist_item_table} VALUES(:playlist_id, :song_id, :file, :title, :artist, :album, :created_at, :updated_at)", ([{
                "playlist_id": 1,
                "song_id": 1,
                "file": "Persona 5 OST - Beneath the Mask.mp3",
                "title": "Beneath the Mask",
                "artist": "Persona",
                "album": "Persona 5",
                "created_at": "23-07-2026 11:12", 
                "updated_at": "23-07-2026 11:12"
            }, {
                "playlist_id": 1,
                "song_id": 2,
                "file": "Enter Pharloom - Hollow Knight Silksong OST Official Soundtrack Original Score.mp3",
                "title": None,
                "artist": None,
                "album": None,
                "created_at": "23-07-2026 11:12", 
                "updated_at": "23-07-2026 11:12"
            }, {
                "playlist_id": 1,
                "song_id": 3,
                "file": "Hades II - Coral Crown.mp3",
                "title": "Coral Crown",
                "artist": "Hades",
                "album": "Hades II",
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
        db.close()

        playlists = []
        for playlist_data in data:
            playlists.append(playlist.playlist(playlist_data[0], playlist_data[1], playlist_data[2], playlist_data[3], playlist_data[4], playlist_data[5]))

        return playlists

    def getSongsFromPlaylist(self, playlist_id: int):
        sql = f'''SELECT song_id, {self.song_table}.file, {self.playlist_item_table}.title, {self.song_table}.title, {self.playlist_item_table}.artist, {self.song_table}.artist, {self.playlist_item_table}.album, {self.song_table}.album, {self.song_table}.duration, {self.song_table}.source, {self.playlist_item_table}.created_at, {self.playlist_item_table}.updated_at
            FROM {self.playlist_item_table} 
            INNER JOIN {self.song_table}
            ON {self.playlist_item_table}.song_id = {self.song_table}.id
            WHERE {self.playlist_item_table}.playlist_id IS {playlist_id};'''

        db = self.database.cursor()
        data = db.execute(sql).fetchall()
        db.close()

        songs = []
        for song_data in data:
            songs.append(song.song(
                song_data[0], # id
                song_data[1], # file
                song_data[2] if song_data[2] is not None else song_data[3], # title
                song_data[4] if song_data[4] is not None else song_data[5], # artist
                song_data[6] if song_data[6] is not None else song_data[7], # album
                song_data[8], # duration
                song_data[9], # source
                song_data[10], # created_at
                song_data[11], # updated_at
            ))

        return songs

    def createTable(self, db, table, fields):
        sql = f"CREATE TABLE {table} ("
        first = True
        for field in fields:
            sql = sql + (" " if first else ", ") + field
            first = False
        sql = sql + ")"

        db.execute(sql)



