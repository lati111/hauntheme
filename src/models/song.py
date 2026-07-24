
class song:
    def __init__(self, id, file, title, artist, album, duration, source, created_at, updated_at):
        super().__init__()
        self.id = id
        self.file = file
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration
        self.source = source
        self.created_at = created_at
        self.updated_at = updated_at