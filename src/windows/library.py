from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QTableWidget, QTableWidgetItem, QAbstractItemView
from PySide6.QtCore import Signal, Qt
from services import database

class Page(QWidget):
    go_home = Signal()
    db = database.DB()

    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout(self)

        btn_back = QPushButton("< Back")
        btn_back.setMaximumSize(80, 30)
        btn_back.clicked.connect(self.go_home)

        top_row = QHBoxLayout()
        top_row.addWidget(btn_back)
        top_row.addStretch()
        self.layout.addLayout(top_row)

        title = QLabel("Library Page")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.layout.addWidget(title)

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

    def init(self):
        self.renderPlaylists()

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
