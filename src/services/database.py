import sqlite3
from models import playlist

class DB:
    database = sqlite3.connect("data/hauntheme.db")
    playlist_table = "PLAYLIST"

    def __init__(self):
        super().__init__()
        self.validateDatabaseSchema()

    def validateDatabaseSchema(self):
        db = self.database.cursor()

        if (not self.tableExists(db, self.playlist_table)):
            print("playlist table missing, creating")
            db.execute(f"CREATE TABLE {self.playlist_table} (id INTEGER PRIMARY KEY AUTOINCREMENT, name varchar(64) NOT NULL, description TEXT NOT NULL, tags TEXT, created_at TEXT NOT NULL, updated_at TEXT NOT NULL)")

            data = ([{"name": "test playlist", "description": "a test only playlist", "tags": "debug,test", "created_at": "23-07-2026 11:12", "updated_at": "23-07-2026 11:12"}])
            db.executemany(f"INSERT INTO {self.playlist_table} VALUES(NULL, :name, :description, :tags, :created_at, :updated_at)", data)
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


