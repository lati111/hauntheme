from PySide6.QtWidgets import  QHBoxLayout, QLabel, QPushButton, QSizePolicy, QSpacerItem
from PySide6.QtCore import Signal, Qt
from windows import window

class Page(window.Window):
    go_play = Signal()
    go_library = Signal()
    go_download = Signal()

    def __init__(self, index, navigator):
        super().__init__(index, navigator)

        self.layout.addSpacerItem(QSpacerItem(20, 80, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))

        title = QLabel("Home")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.layout.addWidget(title)

        self.layout.addSpacerItem(QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))

        for label, signal in [("Play", self.go_play), ("Library", self.go_library), ("Download", self.go_download)]:
            btn = QPushButton(label)
            btn.setMinimumSize(200, 40)
            btn.clicked.connect(signal)
            row = QHBoxLayout()
            row.addStretch()
            row.addWidget(btn)
            row.addStretch()
            self.layout.addLayout(row)

        self.layout.addSpacerItem(QSpacerItem(20, 80, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))
