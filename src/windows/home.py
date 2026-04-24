from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QSizePolicy, QSpacerItem
from PySide6.QtCore import Signal, Qt


class Page(QWidget):
    go_play = Signal()
    go_library = Signal()
    go_download = Signal()

    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)

        layout.addSpacerItem(QSpacerItem(20, 80, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))

        title = QLabel("Home")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        layout.addSpacerItem(QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))

        for label, signal in [("Play", self.go_play), ("Library", self.go_library), ("Download", self.go_download)]:
            btn = QPushButton(label)
            btn.setMinimumSize(200, 40)
            btn.clicked.connect(signal)
            row = QHBoxLayout()
            row.addStretch()
            row.addWidget(btn)
            row.addStretch()
            layout.addLayout(row)

        layout.addSpacerItem(QSpacerItem(20, 80, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))
