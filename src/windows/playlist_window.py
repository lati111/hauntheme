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
        
        self.title.setText(playlist.title) # Set title


        #self.renderPlaylists()

    def createSongTable(self):
        # Create playlist table
        table = QTableWidget()
        table.setRowCount(0) # Placeholder for real value
        table.setAlternatingRowColors(True)
        table.setSortingEnabled(True)
        table.setEditTriggers(QAbstractItemView.EditTriggers.NoEditTriggers)
        table.verticalHeader().setVisible(False)

        # Set table headers
        table.setColumnCount(5)
        table.setHorizontalHeaderLabels(["ID", "Name", "Description", "Tags", ""])
        table.setColumnWidth(0, 0)
        table.setColumnWidth(1, 160)
        table.setColumnWidth(2, 400)

        self.layout.addWidget(table)
        self.table = table

    def renderPlaylists(self):
        playlists = self.db.getPlaylists()
        self.table.setRowCount(len(playlists))

        for i, playlist in enumerate(playlists):
            name = QTableWidgetItem(playlist.name)
            self.table.setItem(i, 0, name)

            name = QTableWidgetItem(playlist.name)
            self.table.setItem(i, 1, name)

            description = QTableWidgetItem(playlist.description)
            self.table.setItem(i, 2, description)

            tags = QTableWidgetItem(playlist.tags)
            self.table.setItem(i, 3, tags)

            openBtn = QPushButton("Open")
            openBtn.setMaximumSize(80, 30)
            openBtn.clicked.connect(lambda: print("test"))
            self.table.setCellWidget(i, 4, openBtn)
