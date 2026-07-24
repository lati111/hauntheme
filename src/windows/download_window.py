from PySide6.QtWidgets import QLabel
from PySide6.QtCore import Signal, Qt
from windows import window

class Page(window.Window):
    go_home = Signal()

    def __init__(self, index, navigator):
        super().__init__(index, navigator)

        title = QLabel("Download Page")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.layout.addWidget(title)

        placeholder = QLabel("Placeholder content for the download page.")
        placeholder.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.layout.addWidget(placeholder)

        self.layout.addStretch()
