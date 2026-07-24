from PySide6.QtWidgets import QLabel, QPushButton, QTableWidget, QTableWidgetItem, QAbstractItemView
from PySide6.QtCore import Signal
from services import database
from windows import window

class Page(window.Window):
    go_home = Signal()
    db = database.DB()

    def __init__(self, index, navigator):
        super().__init__(index, navigator)

        self.title = QLabel("Playlist")
        self.layout.addWidget(self.title)

        self.createSongTable()

    def init(self, playlist):
        self.playlist = playlist
        self.title.setText(playlist.name) # Set title

        self.renderSongs()

    def createSongTable(self):
        # Create playlist table
        table = QTableWidget()
        table.setRowCount(0) # Placeholder for real value
        table.setAlternatingRowColors(True)
        table.setSortingEnabled(True)
        table.setEditTriggers(QAbstractItemView.EditTriggers.NoEditTriggers)
        table.verticalHeader().setVisible(False)

        # Set table headers
        table.setColumnCount(6)
        table.setHorizontalHeaderLabels(["ID", "File", "Title", "Artist", "Album", "Duration"])
        table.setColumnWidth(0, 0)
        table.setColumnWidth(1, 0)
        table.setColumnWidth(2, 200)
        table.setColumnWidth(3, 120)
        table.setColumnWidth(4, 120)
        table.setColumnWidth(5, 60)

        self.layout.addWidget(table)
        self.table = table

    def renderSongs(self):
        songs = self.db.getSongsFromPlaylist(self.playlist.id)
        self.table.setRowCount(len(songs))

        for i, song in enumerate(songs):
            self.table.setItem(i, 0, QTableWidgetItem(song.id))
            self.table.setItem(i, 1, QTableWidgetItem(song.file))
            self.table.setItem(i, 2, QTableWidgetItem(song.title))
            self.table.setItem(i, 3, QTableWidgetItem(song.artist))
            self.table.setItem(i, 4, QTableWidgetItem(song.album))
            self.table.setItem(i, 5, QTableWidgetItem(str(song.duration)))
