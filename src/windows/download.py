from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton
from PySide6.QtCore import Signal, Qt


class Page(QWidget):
    go_home = Signal()

    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)

        btn_back = QPushButton("< Back")
        btn_back.setMaximumSize(80, 30)
        btn_back.clicked.connect(self.go_home)
        top_row = QHBoxLayout()
        top_row.addWidget(btn_back)
        top_row.addStretch()
        layout.addLayout(top_row)

        layout.addStretch()

        title = QLabel("Download Page")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        placeholder = QLabel("Placeholder content for the download page.")
        placeholder.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(placeholder)

        layout.addStretch()
